# Tests

## Transfer and update

When installing this common harness in another repository or using it to
update that repository's harness, run only the harness tests and installation
checks. From the confirmed receiving root, pass pytest the explicit harness
directory and use common's configuration:

```sh
PYTEST_ADDOPTS= PYTEST_PLUGINS= PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  .venv/bin/python -m pytest -c harness/common/testing/pytest.ini \
  --confcutdir=harness/common/testing harness/common/testing/tests
```

Keep application and receiving-project tests out of collection and execution,
including tests under an existing `harness/project`. Never add the receiving
root or `.` as a pytest target or use the whole-project runner for a transfer.
Keep the receiving project's pytest configuration intact.

To verify scope on a disposable receiving repository, place identifiable
tests in the explicit harness directory and outside it (application tests and
project tests under `harness/project`). Add `--collect-only -q` to the transfer
command and check the collected node IDs, then run the transfer command and
check that only the harness tests ran.

Run startup and repeat it in each isolated installation: common in a clean
repository and common in a repository with an existing `harness/project`.
Check the existing project's file set and bytes before and after both starts,
and compare the working instruction set and bytes with the canonical sources.
In each scenario observe real Codex and Claude Code sessions discovering and
loading the instructions. A file comparison verifies copy integrity only.

Report in separate sections:

- **Harness tests** — command, actual scope, exit code and counts passed,
  failed and skipped. Record collection separately.
- **Codex** — version, command, status and observed result per installation mode
  for the first and repeated startup, including discovery and loading.
- **Claude Code** — record the same fields from its own runs.

For each client use «пройдено», «не пройдено» or «не проверено». Give the reason
for skipped checks. Determine each client's status from its own observations.

## Python dependencies and general project testing

До итогового полного прогона для созданного или изменённого Python-кода прочитай файл `harness/common/skills/comm-run-project-checks/references/python-static-checks.md`.

Python 3.9+, uv; reuse .venv. From the confirmed root:

```sh
uv venv .venv
uv pip sync --python .venv/bin/python harness/common/testing/requirements.lock
```

For a whole-project test task, use `.venv/bin/python -m pytest .` or
`.venv/bin/python harness/common/scripts/run_tests.py`. Collect all recognized
project tests recursively. Exclude only the two trees with
`--ignore=harness/common/inbox` and `--ignore=harness/project/inbox`; retain
standard service/venv exclusions. Active before/candidate/source names elsewhere
are not exclusions; extra active exclusions need a reason. Runner must not
enumerate historical editions.

Use a checked FILE/DIR for a target, without adding the root. Explicit inbox
targets remain available; check pytest version/hooks. Mixed root+target may
include neighboring editions: report actual scope, no full/exclusion guarantee.
pytest uses one config, not nested configs; use checked `-c CONFIG TARGET`
when needed, accounting for cwd/rootdir.

Use the common pytest.ini template only without an active config.
Otherwise merge root scope, both ignores and needed import mode into its format;
preserve patterns, markers, plugins/options and project. Never shadow it with
pytest.ini. Common needs no plugins; autoload diagnostics must not mask required app plugins.

Report command/scope/completion/exit/gaps. Empty/collect-only is not a pass;
target success is not full success. Startup needs no test dependencies.
Для проверки зависимостей и покрытия прочитай файл `harness/common/docs/2026-10-06-run-tests.md`.
