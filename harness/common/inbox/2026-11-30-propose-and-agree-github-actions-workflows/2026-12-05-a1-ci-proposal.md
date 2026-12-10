# Предложение по GitHub Actions для A1

На 2026-12-05 GitHub показывает публичный репозиторий OctaDim/A1_ETL_SQL и ветку по умолчанию `main` на `1923f90a157fceadc2a65ecf05b2d952180c5192`. На этом SHA дерево Git не содержит `.github`. Команды и требования сверены в том же дереве. [Репозиторий](https://github.com/OctaDim/A1_ETL_SQL), [README.md](https://github.com/OctaDim/A1_ETL_SQL/blob/1923f90a157fceadc2a65ecf05b2d952180c5192/README.md), [frontend/README.md](https://github.com/OctaDim/A1_ETL_SQL/blob/1923f90a157fceadc2a65ecf05b2d952180c5192/frontend/README.md).

| Ubuntu Linux x64 | Метка | vCPU | RAM | SSD |
| --- | --- | ---: | ---: | ---: |
| Публичный репозиторий | `ubuntu-24.04` | 4 | 16 ГБ | 14 ГБ |
| Приватный репозиторий | `ubuntu-24.04` | 2 | 8 ГБ | 14 ГБ |

Параметры сверены 2026-12-05. Для первого полного прогона A1 предложен стандартный публичный `ubuntu-24.04`. Oracle 19c требует 4 CPU и 8 GiB RAM, а Compose A1 использует `linux/amd64`, `SYS_ADMIN`, `/dev/fuse` и `shm_size: 4g`. Приватный стандартный профиль ниже требования Oracle по CPU. Для публичной VM нужны измерения оставшегося места после установки зависимостей, распаковки Oracle и инициализации БД, проверка доступа к registry, наличия FUSE и успешного старта полного набора сервисов. Пригодность runner пока не подтверждена. [Документация GitHub](https://docs.github.com/en/actions/reference/runners/github-hosted-runners#supported-runners-and-hardware-resources), [требования Oracle](https://github.com/oracle/adb-free/blob/main/container_registry_readme.md#container-cpumemory-requirements), [compose.yaml](https://github.com/OctaDim/A1_ETL_SQL/blob/1923f90a157fceadc2a65ecf05b2d952180c5192/oracle/compose.yaml).

## Предложение для пилота

Одна временная CI-ветка в A1 на основе проверенного `main`, событие `push` только на эту ветку и один хостовый job на `ubuntu-24.04`. После согласования добавить workflow и запустить его на точном SHA пилотной ветки. В Actions сохранить URL запуска, source SHA, проверенный SHA с добавленным workflow, тип и версию образа runner и итог каждого обязательного шага.

1. Проверить Docker Engine, Compose, `/dev/fuse`, свободное место workspace и Docker Root Dir. Записать ОС, архитектуру, vCPU и RAM. Подготовить Python 3.12 и `uv`.
2. В `frontend/` подготовить Node проектным `scripts/node-runtime.sh`, выполнить `npm ci`, `npm run build` и установку Chromium по README. Из корня выполнить `uv run --locked python -m pytest -q tests/unit`.
3. Запустить `./scripts/local-up.sh --demo`. Подтвердить здоровье Oracle через SQL и FastAPI, готовность Airflow и frontend. Из корня выполнить `uv run --locked python -m tests.integration.test_oracle_integration` и `uv run --locked python -m tests.integration.test_service_integration`.
4. В `frontend/` выполнить `npm run test:browser` с `A1_TEST_WEB_URL=http://127.0.0.1:3000` и проектным `PLAYWRIGHT_BROWSERS_PATH`. Сервис, опубликованные порты и Chromium используют одну VM. Сохранить итоги и журнал без секретов. При любом исходе остановить тестовый стенд через `./scripts/local-up.sh --stop`.

Для штатного PR после успешного пилота предложить запуск на `pull_request`, включая обновление head, с записью SHA head и реально проверенной ревизии интеграции. Обязательный итоговый статус должен завершаться успешно только при успехе каждого обязательного шага. Условие итогового шага должно обеспечивать его запуск после ошибки или пропуска. При настройке защиты отдельно проверить блокировку слияния при ошибке, пропуске, отсутствии проверки и при старом результате после смены SHA. Для проверки правил уровня репозитория, если реальные настройки A1 трогать рано, нужен отдельно согласованный нейтральный репозиторий с сопоставимой конфигурацией. Пилот в CI-ветке не подтверждает принудительную защиту веток. [Документация GitHub об обязательных проверках](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks#handling-skipped-but-required-checks).

Статус предложения — ожидает решения. Pilot SHA и URL запуска ещё отсутствуют. Изменение временной ветки A1 и запуск job требуют отдельного согласования.
