# Пилот OctaDim/A1_ETL_SQL

Срез на 2026-11-30. Проверен локальный SHA `80b3fae00d89b001a4d93fed597d0da7543448b2` (локальная `deploy` и HEAD ветки `octadim/setup-ci-cd-workflow`). Удалённая `main` — `e579a5b1cd498d2782d0bfbd4e487ee894265a23` без защиты. GitHub API вернул 404 для `deploy`, пустые rulesets, `allow_auto_merge=false` и `delete_branch_on_merge=false`. В локальном SHA отсутствуют GitHub Actions workflow. Локальная `deploy` содержит 98 коммитов поверх текущей `main`. `main` — кандидат начальной границы, которую нужно подтвердить перед первым релизом.

## Проектные команды и тестовый runner

| Проверка | Команда или наблюдаемый результат |
|---|---|
| Сборка frontend | `npm ci` и `npm run build` в `frontend/` после подготовки Node по документации проекта |
| Python | `uv run --locked python -m pytest -q tests/unit` |
| Запуск и здоровье | `./scripts/local-up.sh --demo` в изолированном клоне с тестовыми настройками. Подтвердить SQL через FastAPI `/health`, работоспособность API и heartbeat/DAG Airflow |
| Интеграция Oracle и сервиса | `uv run --locked python -m tests.integration.test_oracle_integration` и `uv run --locked python -m tests.integration.test_service_integration` |
| Настоящий браузер | Подготовленный Chromium, `A1_TEST_WEB_URL=http://127.0.0.1:3000 npm run test:browser` в `frontend/` с проектным `PLAYWRIGHT_BROWSERS_PATH`. Проверить веб-кабинет, вход и взаимодействие с сервисами |
| Runner E2E | Linux x86-64, Python ≥3.12, Docker Engine и Compose, рабочий `/dev/fuse`, доступность образа Oracle и зависимостей, минимум по документации проекта около 8 ГБ для Docker. Точные label, таймаут и ресурсы проверить на выбранном runner |

Команды подтверждены по `README.md`, `frontend/README.md`, `frontend/package.json` и `frontend/tests/browser.mjs` указанного SHA. Результаты локального прогона и ограничения фиксируются отдельно. Конфигурации, тестовые данные и credentials задаются для одноразового стенда. Для публичных вкладов полномочный merge-процесс обращается к метаданным GitHub. Прогон произвольного кода PR выполняется с ограниченными правами в изоляции от полномочного процесса и чувствительных runner.

## Настройка и приёмка на GitHub после отдельного разрешения

1. Подтвердить bootstrap SHA и начальную границу до первой отправки `deploy`. Договориться о проектной конфигурации workflow и runner. Начать со сборки, Python и сквозного запуска на тестовом стенде.
2. Для обеих целевых веток зарегистрировать обязательный итоговый job. Он выполняется после трёх обязательных задач при `always()` и возвращает успех только при `success` каждой. Пропуск workflow оставляет обязательную проверку без успеха. Правила защиты должны требовать результат доверенного источника для текущей интеграции. Изменения конфигурации CI не могут самостоятельно снять проверку.
3. Включить auto-merge и настроить методы по целям: `deploy` принимает merge-коммит, `main` — squash. Для `main` потребовать PR строго из `deploy` этого же репозитория и запретить прямые обновления. Перед включением проверить сценарии обычного GitHub merge и прямого пуша с нужными ролями. Для `deploy` проверить изоляцию исключения на прямой push от обязательных PR-проверок. Возможный bypass требует отдельного решения.
4. Для `deploy` → `main` привязать подтверждение локальных проверок и списка к текущему head. Обязательный статус доверенного источника должен переоцениваться при изменении head/base. Армировать auto-merge для подтверждённого head или выполнять штатный merge после зелёных обязательных условий с защитой ожидаемого head и актуального результата интеграции.
5. Для границы релиза сохранить проверяемую связь `Deploy-Head: <SHA>`, PR и итогового SHA `main`. Вариант для пилота — трейлер в итоге squash и сверка с зафиксированным результатом PR. Проверить два реальных PR и два непересекающихся списка. До второго релиза сверить записанную границу с первым результатом.
6. Собрать фактические результаты двух переходов. Проверить отдельные случаи, когда обязательный job упал, пропущен или отсутствует, и случай смены SHA с уже включённым auto-merge. Проверить разрешённый прямой пуш `deploy`, отклонённый прямой пуш `main` и отложенный fast-forward после вручную открытого PR.

GitHub может считать пропущенный job успешным с точки зрения защиты ветки, поэтому нужен итоговый job, который сопоставляет фактические результаты зависимостей. Штатный auto-merge может остаться включённым после пуша участника с write-доступом. Обязательная проверка соответствия head нужна и после включения auto-merge. [Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks), [Managing auto-merge](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository), [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).
