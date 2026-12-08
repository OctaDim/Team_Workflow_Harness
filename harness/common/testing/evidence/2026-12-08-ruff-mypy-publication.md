# Публикация проверок Python через Ruff и mypy

Опубликовано 2026-12-08 14:02:45 (Europe/Minsk) в Common Harness. Кандидат — `12d94756df3bd1850b0bd3ad24447f7887b7eecb4a00e4087db151696fd635b9`. SHA-256 манифеста — `fc20e0234a1e313ccfee50a55b83b0f6d7d562d463e749e36f8b54c41b83c9ee`. Пользователь разрешил публикацию этой версии с перечисленными ниже пропусками.

| Канонический файл | Прежний SHA-256 | Опубликованный SHA-256 |
|---|---|---|
| [SKILL.md](../../skills/comm-test-project-behavior/SKILL.md) · `comm-test-project-behavior` | `460bb2cb17aa8285270916792b5486e62edcd4cae99edef475fd1496f1a3ac71` | `1fb6c6206ca9e713dbe92682cab09696a7968ee887239c66682ca21b33912b92` |
| [SKILL.md](../../skills/comm-run-project-checks/SKILL.md) · `comm-run-project-checks` | `edf914e97a5a1625fa075f7fa9c5e773bf8329c43460acaefac35addf8270bad` | `d468336171fca5097c85cf3d01f82b83ad439877c9acdf6980a6f6f81d727ff4` |
| [README.human.md](../../skills/comm-run-project-checks/references/README.human.md) · `references` | Новый файл | `da9c8e3a15a8eae16ee27e83b265084180704c750b751e405cff52b9eca11af7` |
| [python-static-checks.md](../../skills/comm-run-project-checks/references/python-static-checks.md) · `references` | Новый файл | `7ac5cead3bd4c83ce0aa5c49f77221f2836582246ee64c31f6c5b3c1cad997d8` |
| [testing.md](../../skills/comm-install-harness/references/testing.md) · `references` | `e0d23d1add24490178e4694588506b11aaaad70472f598c7126afdd1badbe3b1` | `2ae486bb69a21c66de3e64241e17f6642b544f285f887cfffdca077f8d6bd522` |

Пять файлов перенесены в канон. Десять рабочих копий в `.agents/skills` и `.claude/skills` синхронизированы из канона. Сверены полный состав трёх папок скиллов, хеши всех 15 назначений и их видимость для Git.

## Проверки

- Codex CLI 0.174.0 прошёл 4 из 4 поведенческих сценариев в каждом режиме `common-only` и `common+project`. В обоих режимах агент получил 12 полных правил до первого действия, выполнил точечные проверки после изменения и завершил полный прогон с отдельным результатом каждого инструмента. В сценариях с ошибками Ruff и mypy вернули 1 при успешном pytest. При недоступном Ruff агент продолжил mypy и pytest и отметил полный прогон как неполный. В посторонней задаче обращений к процедуре Python в журнале не было.
- Нативный стартовый контекст Codex и отдельные модельные вызовы через `comm-test-project-behavior` и процедуру установки непроверены. Ссылки и установка этих точек входа проверены локально.
- Claude Code — непроверено в обоих режимах. Итоговый статус проверки — **непроверено**.
- После публикации `python3 -B harness/common/checks/ensure_entrypoint_links.py --check-rules` подтвердил все 12 правил, а `--check-start-entrypoints --no-repair` — входы. Обычный старт завершился с кодом 0 без ремонта после сверки 318 управляемых файлов.
- Полный `python -m pytest .` на опубликованном дереве через pytest 8.4.2 — 219 из 219 тестов, код 0.
