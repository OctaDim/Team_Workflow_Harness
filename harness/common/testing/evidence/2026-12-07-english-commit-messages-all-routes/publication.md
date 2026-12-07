# Публикация инструкций о коммитах 2026-12-07

В common harness опубликован набор `a0287926002ceb7e9c9184dead0534f8ea6794b8f104a2450502faf7782c0a97`. Штатный скрипт сначала обновил три канонических файла, затем синхронизировал пять установленных копий. Канонические файлы и их копии совпали побайтно. Все восемь файлов отслеживаются в Git.

| Канонический файл | SHA-256 до публикации | SHA-256 после публикации |
| --- | --- | --- |
| [comm-task-commit-on-completion.md](../../../rules/comm-task-commit-on-completion.md) | `5c6edf318f06b51d29a40e886a823c64519a3c2c3f89e344276fbe48c4186a58` | `b1d84c45a4711fce9f4a3da9afce154a32a6c8a04165cbf6078dfcdc4a1c7711` |
| [SKILL.md](../../../skills/comm-commit-task-stages/SKILL.md) | `8a9a0383e6265b3d303b8a2adb07c3d270941f4d2113714b3d1b5ffd14c818e5` | `637543b1248e5d4a1ba954e391069f1e3eafe0ec2a8682c03196e2bfce9d0bfc` |
| [message-transfer.md](../../../skills/comm-commit-task-stages/references/message-transfer.md) | `d016cb6a685ac559d147071c3b32b1912a88e00cee8d237b80e64617436be210` | `6a45a4f05b80488db11a3ec049d3ad7e21b7f030e9a1055832a7a1c7e1e71e15` |

Правило синхронизировано в `.claude/rules/`, а скилл и ресурс — в `.agents/skills/` и `.claude/skills/`. После завершения журнал незавершённой публикации отсутствовал.

## Проверка после публикации

- `python3 -B harness/common/checks/ensure_entrypoint_links.py --check-rules` завершился с кодом `0`. Все 12 установленных правил совпали с каноном.
- Проверка `--check-start-entrypoints --no-repair` завершилась с кодом `0`. Все 292 установленных файла скиллов совпали с каноническими.
- Свежий сеанс Codex CLI 0.174.0 в текущем репозитории завершился с кодом `0`. Он прочитал установленный `comm-commit-task-stages` и ресурс сообщений, затем подтвердил английский язык заголовка и тела и обязательность `compound-engineering:ce-commit` вне выбранного маршрута.

| Наблюдение в свежем сеансе Codex | Результат |
| --- | --- |
| Впервые получено нативно | 0 наблюдалось |
| Впервые открыто явно | 12 |
| Размер списка | 12 |
| Уникальных полных текстов | 12 |
| Лишних полных чтений правил | 0 |
| Результат | Пройдено. До первого зависимого действия получены все 12 правил. |

Результаты обоих режимов установки и двух известных падений структурных тестов сохранены в [validation.md](validation.md). Claude Code — непроверенный. Итоговый статус проверки версии — непроверенный.

Решение о публикации этого набора и назначения файлов зафиксированы в исходной заявке. [request.md](../../../inbox/2026-12-07-english-commit-messages-all-routes/request.md) · [publication.json](../../../inbox/2026-12-07-english-commit-messages-all-routes/publication.json) · [publication-approval.json](../../../inbox/2026-12-07-english-commit-messages-all-routes/publication-approval.json)

Публичная редакция регистрационных файлов использует манифест `9e54c0e2ae54dec7b4ee52b76c73dbc7e0eb04021dc6773e3bd4a6de21db80ef`. Хеши установленных инструкций совпадают с хешами в таблице.
