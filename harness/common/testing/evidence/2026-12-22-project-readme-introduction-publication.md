# Публикация требований к вводной части README

2026-12-22. Публикация завершена. Этот отчёт дополняет [2026-12-22-project-readme-introduction.md](2026-12-22-project-readme-introduction.md), SHA-256 `a3c46d05bc3455a2d788f0cbfceb1e1b6a4782fb3e671ce29c46a1e5a30ededa`. Исходная проверка и её ограничения сохранены.

Пользователь разрешил публикацию проверенной редакции `comm-maintain-project-documentation` и закрытие заявки с пропусками из отчёта. В обоих режимах установки проверка Claude Code отсутствует. В Codex подтверждено поведение в восьми сценариях, скрытая доставка и точная хронология чтений не проверены. Решение не меняет результаты клиентских проверок.

Ссылка на решение — `2026-12-22-user-approve-readme-27e34c95-with-reported-gaps`. SHA-256 утверждённого набора — `9a5e26b323b8e25d2cefdc4dd9a9d904908cc1266f10a8dd8446ca4690da07c8`, записи решения — `366cfdb4f8d935583c147e3957bcbee3a2eef071d0ce8d4f1aeee8f49b5fa276`. Проверенная редакция harness до переноса — `dba745797d98909e0acb92c1ba61b46e6730fb54`.

Штатный скрипт `harness/common/scripts/publish_startup_set.py` завершился с кодом 0. Сначала обновлён источник, затем рабочие копии.

- `harness/common/skills/comm-maintain-project-documentation/references/project-readme.md`
- `.agents/skills/comm-maintain-project-documentation/references/project-readme.md`
- `.claude/skills/comm-maintain-project-documentation/references/project-readme.md`

На каждом пути SHA-256 изменился с `a85f6b0fc6bac5f5f8989f3715856e9b8c0ea0a4f4a5998538a22eaa936bfc13` на `27e34c95fc7d2e7334185e8214c2fe9d8d556fe3077c6482537a1581923181e1`. Все пять файлов скилла совпали с проверенной редакцией и отслеживаются Git. Проверены состав и байты всех управляемых копий. Маркер незавершённой публикации отсутствует.

`python3 -B harness/common/checks/ensure_entrypoint_links.py` с параметрами `--check-start-entrypoints --no-repair`, затем `--check-rules` и два запуска без параметров в отдельных процессах дали код 0. Все 15 правил совпали, восстановление не потребовалось. Повторная проверка опубликованной установки через pytest с конфигурацией `harness/common/testing/pytest.ini` и целью `harness/common/testing/tests` прошла с кодом 0, 223 теста без пропусков.
