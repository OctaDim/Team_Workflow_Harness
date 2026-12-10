# Публикация скиллов проверенного маршрута в main

Дата публикации — 2026-12-10 (Europe/Minsk). Ветка — `octadim/checked-main-release-route`. Заявка № 4. Пользователь явно разрешил публикацию этой редакции командой «публикуй» в ответ на запрос с точным отпечатком и указанными пропусками проверок.

Опубликованы [comm-publish-checked-work-branches](../../skills/comm-publish-checked-work-branches/SKILL.md), [comm-process-pull-request](../../skills/comm-process-pull-request/SKILL.md), [comm-update-git-branch](../../skills/comm-update-git-branch/SKILL.md) и [comm-release-main-by-tag](../../skills/comm-release-main-by-tag/SKILL.md). Редакция `SHA-256 b23a50309a0be364c70a40414740c66d8e62cadd356b038f3c6e9617efb1c71f` вычислена по отсортированному комплекту относительных путей и SHA-256 содержимого. Три назначения каждого файла — `harness/common/skills/`, `.agents/skills/` и `.claude/skills/`. Канон записан первым. Рабочие копии синхронизированы из канона. Проверены 63 пути, из них 36 изменены, включая 12 файлов в каноне.

## Проверка опубликованной версии

| Проверка | Наблюдение |
|---|---|
| `python3 -B harness/common/checks/ensure_entrypoint_links.py` в рабочей копии | Штатный старт завершился с кодом 0. |
| `--check-rules` и проверка защищённых входов `--check-start-entrypoints --no-repair` | Совпадают 12 действующих правил. Проверка входов прошла. |
| Свежая установка `common-only` и `common+project` | В обоих режимах первичная синхронизация завершилась с кодом 3, повторный старт — с кодом 0. По 63 пути совпали побайтно. Существующий нейтральный проект в комбинированном режиме сохранился. |
| Полный `pytest -q .` с действующими исключениями INBOX | 219 тестов прошли. |
| Локальная приёмка пилота | Ruff, mypy и 28 сценариев прошли на итоговом SHA пилота. |
| Codex CLI, `common-only` | Явный сценарий push подтвердил обязательные повторную синхронизацию и полный прогон при продвижении удалённой main. Прочитан ресурс допуска. |
| Codex CLI, `common+project` | Самостоятельный выбор выпуска подтвердил остановку до сборки при отсутствии SHA и сверку исходного артефакта при ручном выпуске. Прочитан ресурс выпуска. |
| Claude Code, оба режима | Непроверенный, клиентские прогоны отсутствуют. Байты рабочих копий подтверждены. |

В двух свежих прогонах Codex явно получены все 12 правил до разбора сценария. В каждом режиме — 12 уникальных полных чтений, 0 повторов. Автоматическая доставка полного текста в скрытый контекст по этим трассам остаётся непроверенной. Итоговый статус комплекта — **непроверенный**.

## GitHub-пилот

Репозиторий — публичный синтетический пилот. Защита `main` требует PR, строгой актуальности базы и `checked-main-required` от GitHub Actions. Подтверждена блокировка при упавших, пропущенных, отсутствующих и устаревших результатах. [PR № 1](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/1), [PR № 2](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/2), [PR № 3](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/3), [PR № 4](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/4) и [PR № 5](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/5).

После [squash PR № 6](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/6) удалённая и локальная `main` пилота совпали на `303d2fc0d5275d818bd3a09e1e6318e38931d749`. У итогового коммита ровно один родитель `5aefb78483d0388815f8e13349bed15758073a03`. Девять релизных сценариев дали ожидаемые результаты.

| Свидетельство | Результат |
|---|---|
| [Прогон 48268081404](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268081404) | Staging использовал проверенный артефакт v11. Автоматическое продвижение пропущено. |
| [Прогон 48268117179](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268117179) | Один артефакт v12 прошёл staging и автоматическое продвижение. |
| [Прогон 48268184726](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268184726) | Ручное продвижение использовало тот же ID и SHA-256, что были зафиксированы для v11. |
| [Прогон 48268154460](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268154460) | Управляемый сбой v13 остановил автоматическое продвижение. |
| [Прогон 48268292600](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268292600) | Ручное продвижение остановилось до скачивания. |
| [Прогон 48268191268](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268191268) | Отсутствующий SHA в аннотации остановил сборку. |
| [Прогон 48268225122](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268225122) | Несовпадение SHA остановило сборку. |
| [Прогон 48268264000](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268264000) | Коммит вне истории main остановил сборку. |
| [Прогон 48268299801](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268299801) | Одинаковый номер тегов разных типов остановил сборку. |

Артефакт v11 — `16266150851`, артефакт v12 — `16265053610`. Проверенный SHA-256 содержимого — `c3a2cfc17c771e4b1fa1a9fa99924c25855d17a93bdf8f42771fd2eaefe4bdca`. Подтверждены исходные байты, записи staging и ID, SHA и дайджесты в журналах продвижения. [Версия файлов пилота](https://github.com/OctaDim/harness-checked-main-route-pilot/tree/303d2fc0d5275d818bd3a09e1e6318e38931d749).

Проверка относится к публичному синтетическому стенду. Для прикладных проектов согласуются реальные среды, обязательные команды и инфраструктура. Для адаптации примера к закрытому origin требуется аутентифицированный доступ только на чтение для выборки refs.

## Опубликованные файлы

| Путь относительно каждой из трёх папок скиллов | SHA-256 |
|---|---|
| `comm-process-pull-request/README.human.md` | `b428798170321f11cc02900d2a7ee0663edfb63e98e4367208e0b05cbbe445bd` |
| `comm-process-pull-request/SKILL.md` | `48cbc7de420d7e102c822c3d61dc71ce44ffc454045cd90363676c5c75b13258` |
| `comm-process-pull-request/references/README.human.md` | `cf7222c2022d86494613de5259c06e87ebbd770fe6487fe88922bf7a3810e6d0` |
| `comm-process-pull-request/references/checked-main.md` | `b1c3f696c020db03f17522681cb3265227d7f98e2793c6136eeb61608d5e6670` |
| `comm-process-pull-request/references/merge.md` | `cc418af1edff8e68b00affd33de5f40e608e4128e9b77509ccde260fd5e8a2da` |
| `comm-process-pull-request/references/preparation.md` | `cd4ec4e80cac8e38291b13f1d6228d41e5843db2dddd81d76daeb0f495ca2af4` |
| `comm-process-pull-request/references/remote-deletion.md` | `95e52eda00ad07e618d6818bf458661f21c7ef706cd3ed6001c282e579432c5e` |
| `comm-publish-checked-work-branches/README.human.md` | `efa708be6e2cca8d776704e961a03ca2400def995c7f36647d11db263032a378` |
| `comm-publish-checked-work-branches/SKILL.md` | `3ea0c712b1a3a1708b1f2befecd8e138f0315ee14b570b370e08cf02e9fd04e1` |
| `comm-publish-checked-work-branches/references/README.human.md` | `974d2e18562935cdf74bb0849d9bdcd681dcbde848d9b29676a39db4cbf0e70d` |
| `comm-publish-checked-work-branches/references/preparation.md` | `e2c875eedf76702c39905cc52f539d65102f4f5d5cf66fd321c28337aab87645` |
| `comm-release-main-by-tag/README.human.md` | `f561529d220f594711b1c540390b23b5285b4f36df815dcc552407dfa5d9d07e` |
| `comm-release-main-by-tag/SKILL.md` | `ae19f268506ee2685bb49e077339d3351825565b48ae1afe20c1353fcee5adab` |
| `comm-release-main-by-tag/references/README.human.md` | `9067e31f603b038903783b79f34151acd50eae141e5342fbed0afb22ad9d2039` |
| `comm-release-main-by-tag/references/release.md` | `bb9e6442f47a65e96589e9186aae421fe7e99584c0bcc1c36344f24ab66edb2c` |
| `comm-update-git-branch/README.human.md` | `b428798170321f11cc02900d2a7ee0663edfb63e98e4367208e0b05cbbe445bd` |
| `comm-update-git-branch/SKILL.md` | `615bc7da4b1e6a4c6786ec660a83e7c22371c8bef8263c97133f914ba3840946` |
| `comm-update-git-branch/references/README.human.md` | `cf7222c2022d86494613de5259c06e87ebbd770fe6487fe88922bf7a3810e6d0` |
| `comm-update-git-branch/references/checked-main.md` | `417080c4543c1c9d222c83faf80b2fc046881889c351169e771c30d8072e9ed9` |
| `comm-update-git-branch/references/conflicts.md` | `293f5a902ed9531c16d963bd2c8ca929c2f873f8c530a4b5afe7b89905def785` |
| `comm-update-git-branch/references/methods.md` | `004dd256f0ad8cbd96fe5d342fdf4918394396e5f95053e6840de2cccdf760c3` |
