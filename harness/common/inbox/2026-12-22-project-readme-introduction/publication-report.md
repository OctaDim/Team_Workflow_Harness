# Публикация вводной части README

2026-12-22. Пользователь явно разрешил опубликовать текущую версию `comm-maintain-project-documentation` и закрыть заявку без проверки в Claude Code, с указанными в отчёте пропусками Codex. Ссылка на решение — `2026-12-22-user-approve-readme-27e34c95-with-reported-gaps` в [publication-approval.json](publication-approval.json).

Основание — [2026-12-22-project-readme-introduction.md](../../testing/evidence/2026-12-22-project-readme-introduction.md), SHA-256 `a3c46d05bc3455a2d788f0cbfceb1e1b6a4782fb3e671ce29c46a1e5a30ededa`. Все пять файлов проверенного скилла совпали с отчётом. Изменяется только [project-readme.md](candidate/comm-maintain-project-documentation/references/project-readme.md). Для штатного скрипта подготовлена побайтно идентичная копия [project-readme.md](candidate/harness/common/skills/comm-maintain-project-documentation/references/project-readme.md).

| Назначение | Путь |
|---|---|
| Канонический ресурс | `harness/common/skills/comm-maintain-project-documentation/references/project-readme.md` |
| Codex | `.agents/skills/comm-maintain-project-documentation/references/project-readme.md` |
| Claude Code | `.claude/skills/comm-maintain-project-documentation/references/project-readme.md` |

Общий SHA-256 до переноса — `a85f6b0fc6bac5f5f8989f3715856e9b8c0ea0a4f4a5998538a22eaa936bfc13`. Утверждённый SHA-256 после переноса — `27e34c95fc7d2e7334185e8214c2fe9d8d556fe3077c6482537a1581923181e1`.

В обоих режимах установки Codex прошёл сценарии явного и неявного выбора, отдельной передачи PDF и посторонней задачи. Скрытая доставка, точный порядок чтений и момент срабатывания условия не подтверждены. Для пробного вызова нет полных метрик, для прежней версии нет сопоставимых фактических замеров. В Claude Code оба явных запуска остановились до проверки поведения из-за отсутствия авторизации, остальные сценарии не запускались. Статусы сохраняются. Решение распространяется только на эту редакцию и перечисленные в отчёте пропуски.
