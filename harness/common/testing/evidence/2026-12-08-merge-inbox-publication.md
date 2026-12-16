# Публикация comm-merge-inbox-requests

Дата — 2026-12-08 (Europe/Minsk). Опубликована одобренная редакция 2 из коммита `e261f6a023690f47e0ae36450c04d22a9b4171ab`. SHA-256 манифеста — `dd0db200032b60324073a550463fac7f61f4f2361d775ee533fe0a31a66df984`. [publication.json](../../inbox/2026-12-08-merge-inbox-requests/revision-2/publication.json), [publication-approval.json](../../inbox/2026-12-08-merge-inbox-requests/revision-2/publication-approval.json)

| Канонический файл | SHA-256 |
| --- | --- |
| [SKILL.md](../../skills/comm-merge-inbox-requests/SKILL.md) | `59417805f9da4b45fdb5b5a3e4dcf35aa30d888d3f26c01530d698cd3abfe10c` |
| [approval-forms.md](../../skills/comm-merge-inbox-requests/approval-forms.md) | `14a32f142c77cee8838b7927b3b3d749fef8bd3d34a0b3f27576d75bc39197d1` |
| [close-sources.md](../../skills/comm-merge-inbox-requests/close-sources.md) | `8bfb3eda7b553dba27f617d57acb44dc82c7d498f295035558d4e672a535977d` |
| [README.human.md](../../skills/comm-merge-inbox-requests/README.human.md) | `a87297b21149f0fef971ae1ecbfc4567de923256ace3fd2c3d718a71b7bb0bda` |

Транзакция записала канон, затем синхронизировала `.agents/skills/comm-merge-inbox-requests/` и `.claude/skills/comm-merge-inbox-requests/` из канонических файлов. Все 12 обычных файлов совпали с манифестом и видимы в Git. Журнал транзакции закрыт.

## Результаты

- Штатный стартап `python3 -B harness/common/checks/ensure_entrypoint_links.py` на рабочей установке завершился с кодом 0. `--check-rules` подтвердил совпадение всех 12 обязательных правил.
- Свежий запрос `skills/list` через `codex app-server` обнаружил одну включённую запись из `.agents/skills/comm-merge-inbox-requests/SKILL.md`.
- Полный `python -B -m pytest -p no:cacheprovider .` на рабочей установке с опубликованным скиллом — 219 из 219, код 0, Python 3.12.15 и pytest 8.4.2. Обе проверки путей к ресурсам прошли. [2026-12-08-merge-inbox-publication-attempt.md](2026-12-08-merge-inbox-publication-attempt.md)
- Приёмка точной редакции до переноса — Quick Validate пройден, Plugin Eval A/100, ноль ошибок и предупреждений. Codex CLI 0.174.0 прошёл нативные сценарии в `common-only` и `common+project`. Проверены явное и неявное обнаружение, отсутствие наблюдаемого чтения на посторонней задаче, совпадающие, различающиеся и уникальные пункты, сверка пропуска, сохранение и отдельное подтверждение отмены исходников. Хеши трасс и снимков заявок сохранены в постоянной сводке с SHA-256 `17e822f661646c7497beb3a6a613f06c627427f83384658e4951ec5afeee76c8`. [2026-12-08-merge-inbox-codex-results-revision-2.json](2026-12-08-merge-inbox-codex-results-revision-2.json)

**Codex — проверено в обоих режимах. Claude Code — непроверено. Итоговый статус — непроверенный.**

[request.md](../../inbox/2026-12-08-merge-inbox-requests/request.md)
