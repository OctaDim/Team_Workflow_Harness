# Допуск к публикации comm-merge-inbox-requests

Дата — 2026-12-08 (Europe/Minsk). Проверенная редакция и сценарии зафиксированы в коммите 7a497ef8097ae6bbbc4ff9dacecf0f9831ab0bde. Пользователь ответил «публикуй» в том же чате после итогов этой редакции.

Отчёт приёмки имеет SHA-256 267e4317657f78d89012bf695b535fd1514af94af06f823b8862cb3d8683338c. Сводка нативных трасс имеет SHA-256 18e96774ef28f388e0338d900c3406e640db8e51b06a801f375497b6afcb169b. [2026-12-08-validation.md](2026-12-08-validation.md), [2026-12-08-codex-results.json](2026-12-08-codex-results.json)

| Клиент и режим | Статус | Факт |
| --- | --- | --- |
| Codex common-only | Пройден | Выбор основной, согласование, явное исключение, сохранение, отдельное согласие и выборочная отмена. |
| Codex common+project | Пройден | Сверка, групповая отмена и отдельный вопрос о заявке, добавленной к списку в ответе. |
| Claude Code common-only | Не проверен | Нативный прогон пропущен. |
| Claude Code common+project | Не проверен | Нативный прогон пропущен. |

Quick Validate пройден, Plugin Eval — A/100 без ошибок и предупреждений, pytest — 219 из 219. Итоговый статус — непроверенный. Публикация одобрена для перечисленных файлов с указанным объёмом проверок.

| Назначение | До публикации | SHA-256 после публикации |
| --- | --- | --- |
| harness/common/skills/comm-merge-inbox-requests/README.human.md | отсутствует | a87297b21149f0fef971ae1ecbfc4567de923256ace3fd2c3d718a71b7bb0bda |
| harness/common/skills/comm-merge-inbox-requests/SKILL.md | отсутствует | 2ab8df8db6193ab949365d3ae6f399a497363e97fd9a6fc295ca09f1f95ff36f |
| harness/common/skills/comm-merge-inbox-requests/approval-forms.md | отсутствует | 14a32f142c77cee8838b7927b3b3d749fef8bd3d34a0b3f27576d75bc39197d1 |
| harness/common/skills/comm-merge-inbox-requests/close-sources.md | отсутствует | 8bfb3eda7b553dba27f617d57acb44dc82c7d498f295035558d4e672a535977d |
| .agents/skills/comm-merge-inbox-requests/README.human.md | отсутствует | a87297b21149f0fef971ae1ecbfc4567de923256ace3fd2c3d718a71b7bb0bda |
| .claude/skills/comm-merge-inbox-requests/README.human.md | отсутствует | a87297b21149f0fef971ae1ecbfc4567de923256ace3fd2c3d718a71b7bb0bda |
| .agents/skills/comm-merge-inbox-requests/SKILL.md | отсутствует | 2ab8df8db6193ab949365d3ae6f399a497363e97fd9a6fc295ca09f1f95ff36f |
| .claude/skills/comm-merge-inbox-requests/SKILL.md | отсутствует | 2ab8df8db6193ab949365d3ae6f399a497363e97fd9a6fc295ca09f1f95ff36f |
| .agents/skills/comm-merge-inbox-requests/approval-forms.md | отсутствует | 14a32f142c77cee8838b7927b3b3d749fef8bd3d34a0b3f27576d75bc39197d1 |
| .claude/skills/comm-merge-inbox-requests/approval-forms.md | отсутствует | 14a32f142c77cee8838b7927b3b3d749fef8bd3d34a0b3f27576d75bc39197d1 |
| .agents/skills/comm-merge-inbox-requests/close-sources.md | отсутствует | 8bfb3eda7b553dba27f617d57acb44dc82c7d498f295035558d4e672a535977d |
| .claude/skills/comm-merge-inbox-requests/close-sources.md | отсутствует | 8bfb3eda7b553dba27f617d57acb44dc82c7d498f295035558d4e672a535977d |
