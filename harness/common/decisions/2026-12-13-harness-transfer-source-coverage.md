# Покрытие тем источника планом переноса harness

**Срез.** `bts-transenergo-epl-server`, ветка `octadim/after-disconnect-branch`, коммит `a4eb35bf52cce0c304bff5db000330673a9d6526`. Сопоставлены темы правил, рабочих инструкций и связанных материалов. Карта показывает место темы в плане. Она не устанавливает статус выполнения или полноту реализации отдельных скиллов. [2026-12-13-harness-transfer-plan-extension.md](2026-12-13-harness-transfer-plan-extension.md)

Группы 1–4 показаны историческим блоком по ранним материалам переноса. В нём учтены настройка harness, проверка фактов и выбор решения, проверка поведения приложения и браузерный дизайн. Восемь задач группы 5 охватывают Git и PR. Темы групп 6–11 зафиксированы в исходном плане продолжения. [2026-11-17-harness-transfer-remaining.md](../handoffs/2026-11-17-harness-transfer-remaining.md)

## Правила источника (`.claude/rules/`)

| Группы | Тема | Файлы источника |
| --- | --- | --- |
| 1–4, 6, 10 | Запуск агентов, барьеры исполнения, размещение правил и продолжение работы | `agent-gates.md`, `claude-config.md` |
| 1–4, 9, 11, 18 | Интерфейс, доступы, доменные состояния, локальные данные и работа при потере связи | `console-ui.md`, `customer-cabinet.md`, `dispatch-order-screen.md`, `driver-ui.md`, `owner-screen.md`, `prototypes.md`, `te5-frontend.md` |
| 1–4, 7 | Проверки поведения, браузерные прогоны и проверки миграций | `testing.md`, `testing-browser.md`, `migration-tests.md` |
| 5, 9, 10 | Git и PR, данные публикации и координация исполнителей | `git-pr.md` |
| 6, 7, 11, 16 | Эксплуатация, диагностика, восстановление и инструкции, сопровождающие изменения | `deploy-prod.md`, `dispatch-order-snapshots.md`, `epl-site.md`, `prod-logs.md`, `shift-operations.md` |
| 7 | Схема, целостность и ограничения базы | `db.md`, `db-constraint-mirrors.md` |
| 8, 9, 12, 14, 15 | Внешние API, фоновые запуски, проверка входа, доставка и ограничение доступа | `chatgpt-plugin.md`, `kontur-api.md`, `max-api.md`, `scheduler.md` |
| 9, 10, 11, 12 | Защита сообщений, история, доступ к задачам и интерпретация входа | `chat-registry.md`, `linear-mcp.md`, `security.md` |
| 11, 12 | Импорт, извлечение, перепроверка результата, время и расчёты | `dispatch-follow-up.md`, `dispatch-order-llm.md`, `dispatch-order.md`, `dispatch-summary.md`, `equipment-demand.md`, `money.md`, `owner-sheet.md` |
| 13, 14, 18 | Выпуск и обновление клиента, уведомления и офлайн-поведение | `android-twa.md` |
| 14 | События и доставка уведомлений | `notifications.md`, `owner-notifications.md` |
| 15, 6, 9, 10 | Жизненный цикл долговременного агента, обслуживание, доступы и задачи | `openclaw.md` |
| 16 | Исходники и проверка готовых инструкций | `instructions-pdf.md` |
| 17, 8, 9 | Подписание, обмен документами и общие требования к интеграциям | `diadoc.md` |

## Эксплуатационные инструкции (`docs/runbooks/`)

| Группы | Тема | Файлы источника |
| --- | --- | --- |
| 1–4, 6, 10, 16 | Навигация по материалам, старт агента и разработчика, подготовка проверки | `README.md`, `agent-startup.md`, `equipment-review-before-changes.md`, `equipment-ui-visual-check.md`, `frontend-design-archive.md`, `onboarding-developer.md`, `work-shifts.md` |
| 5, 6, 9, 10, 15 | Агентские полномочия, GitHub, артефакты и очереди | `bit-ai-employee-capabilities.md`, `bit-ai-employee-github.md`, `bit-ai-employee-project-map.md`, `bit-ai-employee-session-artifacts.md`, `equipment-workflow-agent-prompts.md`, `mcp-owner-roster.md`, `openclaw-issue-queue.md` |
| 6, 7, 9, 11, 12 | Переключение, диагностика, откат, ручное восстановление и сверка данных | `dispatcher-operations-pilot.md`, `dns-zone-and-outages.md`, `equipment-demand-rollout.md`, `foreman-app-not-opening.md`, `owner-registry-cutover.md`, `reassign-shift-driver.md`, `rollback-dispatch-order-snapshot.md`, `swap-route-objects.md`, `te-309-driver-pool-rollout.md`, `transenergo-deploy.md`, `undo-wrong-route-event.md`, `web-console-deploy.md` |
| 7, 11, 12 | Целостность, выгрузка, воспроизведение импорта и сверка результатов | `catalog-export-for-partner.md`, `dispatch-replay-experiments.md`, `equipment-readiness-integrity.sql`, `internal-waybill-export.md`, `owner-registry-accounting-reconcile.md` |
| 8, 9, 12, 17 | Границы интеграций, доступ к сервисам и проверка обмена | `diadoc-oidc-setup.md`, `epl-autotest-smoke.md`, `issue-ka-credentials.md`, `max-bot-driver-access.md`, `max-linking-activation.md`, `medical-api.md`, `revoke-person-access.md` |
| 9, 10, 14, 15 | Доступы, ресурсы, мониторинг, память и эксплуатация агентных сервисов | `oc-dashboard.md`, `openclaw-epl-lab.md`, `openclaw-epl-operator.md`, `openclaw-holding-operator.md`, `openclaw-local-memory-measurements.json`, `openclaw-local-memory.md`, `openclaw-maintenance.md`, `openclaw-public-ingress.md`, `openclaw-quota-plugin.md`, `openclaw-quota.md`, `openclaw-resources.md`, `openclaw-telegram-knowledge.md` |
| 13, 14, 16, 18 | Установка и обновление приложения, доступность клиентского сценария и доставка уведомлений | `android-emulator-push-test.md`, `appstore-enrollment-bit.md`, `onboarding-driver.md`, `rustore-app-update.md`, `vapid-rotation.md` |
| 16, 17 | Подготовка и выпуск готовых документов, обмен подписанными документами | `batch-epl.md`, `equipment-instruction-pdf.md`, `legal-docx-build.md`, `upd-to-diadoc.md` |

## Архитектурные решения (`docs/decisions/`)

| Группы | Тема | Файлы источника |
| --- | --- | --- |
| 7, 11, 12 | Модель состояния, сверка и запись в согласованный источник данных | `ADR-008-unified-shift-waybill.md`, `ADR-014-write-back-to-owner-sheet.md`, `equipment-demand-implementation-decisions.md` |
| 8, 17 | Семантика внешней операции и электронное подписание | `ADR-009-draftaction-submitted-immediately.md`, `ADR-013-cryptopro-flash-over-cloud-signing.md` |
| 9, 13, 14, 18 | Доступ, клиентская платформа, уведомления и офлайн-работа | `ADR-010-web-first-pwa-over-max-bot.md` |
| 1–4, 6, 8, 17 | Выбор технологии, границы поэтапного включения и зависимость от внешних сервисов | `ADR-011-epl-regulatory-feature-flag.md`, `ADR-012-map-and-geocoding-providers.md` |

## Исследования (`docs/research/`)

| Группы | Тема | Файлы источника |
| --- | --- | --- |
| 1–4, 5, 6, 7, 10, 16 | Дизайн, выбор стека, границы нагрузки, проверки, эксплуатация и карта материалов | `2026-08-03-premium-surfaces-audit.md`, `2026-08-06-frontend-stack-console.md`, `2026-08-16-dns-ru-landscape.md`, `2026-09-08-test-speed.md`, `2026-09-10-bug32-query-growth.md`, `2026-09-10-test-fanout-and-frontend-split.md`, `2026-09-11-hook-version-skew.md`, `2026-09-22-onbording-wazzup.md`, `2026-09-23-backend-split/README.md`, `2026-09-23-backend-split/anchor_sweep.py`, `2026-09-23-backend-split/components.py`, `2026-09-23-backend-split/freq.py`, `2026-09-23-backend-split/probe3.py`, `2026-09-23-test-selection-industry-and-migration-cache.md`, `README.md`, `zero-downtime-deploy.md` |
| 10, 15 | Сверка задач, сессии и обновление агентного сервиса | `2026-08-19-linear-audit/README.md`, `2026-08-19-linear-audit/verdicts.json`, `2026-09-27-openclaw-sessions-and-upgrade.md` |
| 11, 12 | Исходные данные, учёт, сверка и обработка входных материалов | `2026-08-09-catalog-remeasure.md`, `2026-09-07-money-contour.md`, `2026-09-08-reestr-avgust-sentyabr.md`, `2026-09-10-customer-swap-recon.md`, `2026-09-10-pickup-block-recon.md`, `2026-09-28-oplata-voditelej-te-462.md` |
| 13, 16 | Канал распространения и готовые пользовательские инструкции | `2026-08-07-appstore-organization-enrollment.md`, `2026-09-03-instructions-with-screenshots.md` |
| 9, 17 | Свидетельство согласия, подписание и обмен документами | `2026-08-17-esign-fanout/README.md`, `2026-08-17-esign-fanout/VERDICT.md`, `2026-08-17-esign-fanout/scripts/compact.py`, `2026-08-17-esign-fanout/scripts/critic.py`, `2026-08-17-esign-fanout/scripts/extract.py`, `2026-08-20-epd-deadline/VERDICT.md`, `2026-08-28-pep-audit/PLAN-CODE.md`, `2026-08-28-pep-audit/README.md`, `2026-08-28-pep-audit/VERDICT.md`, `2026-09-08-rekvizity-yurlic.md` |
| 8, 11, 12, 18 | Офлайн-действия, доставка после восстановления связи и сопоставление результатов | `2026-08-27-offline-bluetooth-confirmation.md`, `chat-marks-sync-architecture.md` |

## Входные инструкции, скиллы и материалы агентов

| Материалы источника | Группы и темы |
| --- | --- |
| `AGENTS.md`, `CLAUDE.md`, `agent-harness-guide.md`, `.codex/` | 1–4, 5, 6, 9, 10, 14. Старт, правила работы, процедуры Git, проверки, полномочия, делегирование и уведомления. |
| `.agents/skills/`, `.claude/skills/` | 1–4 и 5 для проверок и Git. 8–12 для API, безопасности, ревью, расчётов и обработки входа. 18 для материалов `te5-frontend-history` и `customer-cabinet-history` об офлайн-режиме. |
| `.claude/hooks/`, `.claude/settings.json`, `.githooks/`, `.github/` | 1–4, 5, 6, 10. Подключение правил, проверки и защита ветки, релизы и координация. |
| `docs/agent-prompts/`, `docs/openclaw/skills/` | 1–4, 6–10, 12, 15, 17. Инструкции для исполнителей, эксплуатация, базы и интеграции, приём данных и задач, подпись. |

## Решения по границам тем

- **Офлайн-работа — группа 18.** В `driver-ui.md` и `te5-frontend.md` описан полный сценарий: доступное состояние при потере связи, локальное сохранение пользовательских действий, удержание их связи с исходными пользователем и объектом, сверка результата после возвращения сети. Общие правила безопасного повтора остаются в группе 8, сохранность состояния при обновлении клиента — в группе 13.
- **Подписание и обмен — группа 17.** Тема есть в плане, пользователь отдельно решил пропустить перенос. Общие правила доступа и интеграций сопоставлены с группами 8 и 9.
- **Смена источника данных — группы 6, 11 и 12.** `owner-registry-cutover.md` объединяет подготовку и переключение в production, проверку согласованности данных и сверку результата. Эти части охватывают релиз, применение версии и проверку импорта.
- **Условия исходного продукта.** Конкретные форматы документов, перевозочные и расчётные процедуры, идентификаторы ролей и окружений, выбор провайдера и частные операции остаются в исходном проекте. Их переносимые темы отражены в таблицах.

**Итог.** В проверенном срезе после добавления группы 18 не выявлено другой самостоятельной переносимой темы без места в плане. Сопоставление выполнено по темам исходного harness и указанным сопровождающим материалам. Исходный код приложения, весь архив задач и внешние материалы сплошной проверкой не охватывались.
