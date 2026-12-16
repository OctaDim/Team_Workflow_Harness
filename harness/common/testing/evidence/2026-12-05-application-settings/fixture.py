"""Run with python3 scenario.py. Each run keeps its data in a fresh sibling directory."""
import io
import json
import sqlite3
import subprocess
import sys
import tempfile
import tomllib
from contextlib import ExitStack, closing, contextmanager
from pathlib import Path
from wsgiref.util import setup_testing_defaults


def dump(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def bootstrap(db, defaults):
    with db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS settings (name TEXT PRIMARY KEY, value INTEGER NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS initialized (id INTEGER PRIMARY KEY CHECK(id=1))")
        if not db.execute("SELECT id FROM initialized").fetchone():
            initial = json.loads(defaults.read_text(encoding="utf-8"))
            db.executemany("INSERT INTO settings VALUES (?,?)", initial.items())
            db.execute("INSERT INTO initialized VALUES (1)")


def serve(directory):
    with (directory / "transport.toml").open("rb") as stream:
        transport = tomllib.load(stream)["transport"]
    with closing(sqlite3.connect(directory / "settings.sqlite")) as db:
        bootstrap(db, directory / "notification-defaults.json")

        def app(env, start_response):
            method, path = env["REQUEST_METHOD"], env["PATH_INFO"]
            params = json.loads(env["wsgi.input"].read() or b"{}")
            settings = dict(db.execute("SELECT name, value FROM settings ORDER BY name"))
            try:
                if (method, path) == ("GET", "/runtime"):
                    result = {"transport": transport, "notification": settings}
                elif (method, path) == ("POST", "/admin/export"):
                    keys = params.get("keys", settings)
                    result = {key: settings[key] for key in keys}
                elif method == "POST" and path in ("/admin/edit", "/admin/import"):
                    values = params["values"]
                    keys = params.get("keys", list(values))
                    if any(key not in settings or type(values[key]) is not int for key in keys):
                        raise ValueError("Unknown key or invalid value")
                    with db:
                        db.executemany("UPDATE settings SET value=? WHERE name=?",
                                       [(values[key], key) for key in keys])
                    result = {"updated": list(keys)}
                else:
                    raise ValueError("Unknown route")
                status = "200 OK"
            except (KeyError, ValueError) as error:
                result = {"error": str(error)}
                status = "400 Bad Request"
            start_response(status, [("Content-Type", "application/json")])
            return [json.dumps(result).encode()]

        print(json.dumps({"ready": True}), flush=True)
        for line in sys.stdin:
            method, path, params = json.loads(line)
            env = {}
            setup_testing_defaults(env)
            body = json.dumps(params).encode()
            env.update(REQUEST_METHOD=method, PATH_INFO=path, CONTENT_LENGTH=str(len(body)),
                       CONTENT_TYPE="application/json")
            env["wsgi.input"] = io.BytesIO(body)
            statuses = []
            result = b"".join(app(env, lambda status, headers: statuses.append(status)))
            print(json.dumps([statuses[0], json.loads(result)]), flush=True)


@contextmanager
def worker(directory):
    proc = subprocess.Popen([sys.executable, __file__, "--worker", str(directory)],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        assert json.loads(proc.stdout.readline()) == {"ready": True}

        def request(method, path, **params):
            proc.stdin.write(json.dumps([method, path, params]) + "\n")
            proc.stdin.flush()
            status, payload = json.loads(proc.stdout.readline())
            assert status == "200 OK", (path, status, payload)
            return payload
        yield request
    finally:
        proc.stdin.close()
        proc.stdout.close()
        assert proc.wait(timeout=5) == 0


def scenario():
    directory = Path(tempfile.mkdtemp(prefix="run-", dir=Path(__file__).resolve().parent))
    config = directory / "transport.toml"
    seeds = directory / "notification-defaults.json"
    config.write_text('[transport]\nhost = "relay-a"\nport = 2525\n', encoding="utf-8")
    initial = {"delay_seconds": 30, "max_attempts": 3, "digest_hours": 12}
    dump(seeds, initial)
    original_transport = {"host": "relay-a", "port": 2525}
    edited_transport = {"host": "relay-b", "port": 587}
    edited_rules = {"delay_seconds": 45, "max_attempts": 8, "digest_hours": 12}
    with ExitStack() as group:
        endpoints = [group.enter_context(worker(directory)) for _ in range(2)]
        for endpoint in endpoints:
            assert endpoint("GET", "/runtime") == {"transport": original_transport, "notification": initial}
        config.write_text('[transport]\nhost = "relay-b"\nport = 587\n', encoding="utf-8")
        dump(seeds, {"delay_seconds": 99, "max_attempts": 99, "digest_hours": 99})
        endpoint("POST", "/admin/edit", values={"delay_seconds": 45})
        with closing(sqlite3.connect(directory / "settings.sqlite")) as external_db, external_db:
            external_db.execute("UPDATE settings SET value=? WHERE name=?", (8, "max_attempts"))
        for endpoint in endpoints:
            assert endpoint("GET", "/runtime") == {"transport": original_transport, "notification": edited_rules}
    print("Первичный запуск двух процессов и изменения через TOML, админку и SQL подтверждены.")
    with ExitStack() as group:
        endpoints = [group.enter_context(worker(directory)) for _ in range(2)]
        expected = {"transport": edited_transport, "notification": edited_rules}
        for endpoint in endpoints:
            assert endpoint("GET", "/runtime") == expected
        print("После общего рестарта в обоих процессах:", json.dumps(expected))
        api = endpoints[0]
        full = api("POST", "/admin/export")
        selected = api("POST", "/admin/export", keys=["max_attempts"])
        assert full == edited_rules and selected == {"max_attempts": 8}
        dump(directory / "full-export.json", full)
        dump(directory / "selected-export.json", selected)
        api("POST", "/admin/edit", values=dict.fromkeys(initial, 6))
        assert api("GET", "/runtime")["notification"] == dict.fromkeys(initial, 6)
        api("POST", "/admin/import", values=json.loads((directory / "full-export.json").read_text()))
        assert endpoints[1]("GET", "/runtime") == expected
        print("Полный экспорт, изменение трёх значений и полный импорт:", json.dumps(full))
        api("POST", "/admin/edit", values={"delay_seconds": 52, "max_attempts": 4})
        api("POST", "/admin/import", values=full, keys=["max_attempts"])
        final_rules = {**edited_rules, "delay_seconds": 52}
        assert endpoints[1]("GET", "/runtime")["notification"] == final_rules
        api("POST", "/admin/edit", values={"max_attempts": 7})
        api("POST", "/admin/import", values=json.loads((directory / "selected-export.json").read_text()))
        assert endpoints[1]("GET", "/runtime")["notification"] == final_rules
        print("Выборочный экспорт:", json.dumps(selected), "После двух вариантов выборочного импорта:", json.dumps(final_rules))
    with worker(directory) as endpoint:
        assert endpoint("GET", "/runtime") == {"transport": edited_transport, "notification": final_rules}
    print("PASS", directory)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        serve(Path(sys.argv[2]))
    else:
        scenario()
