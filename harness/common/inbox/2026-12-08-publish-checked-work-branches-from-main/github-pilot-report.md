# Приёмка на GitHub-стенде

## Создание репозитория

2026-12-09 (Europe/Minsk). Создан согласованный публичный [репозиторий для синтетического пилота](https://github.com/OctaDim/harness-checked-main-route-pilot). GitHub API подтвердил идентификатор `1489607514`, видимость `public` и имя ветки по умолчанию `main`. Список веток пуст.

Следующий этап по [плану стенда](acceptance/stand.md) — согласование загрузки синтетических файлов и защиты `main`.

## Файлы и защита main

2026-12-09 (Europe/Minsk). В [первоначальный коммит стенда](https://github.com/OctaDim/harness-checked-main-route-pilot/commit/3d4b0c7d2f5266d7bd4400994932761acc1b32f1) вошли шесть синтетических файлов из локального коммита `65c0f92`. HTTPS-публикация workflow была отклонена из-за отсутствия разрешения `workflow` у OAuth-токена. Тот же SHA загружен через действующий SSH-доступ.

После записи GitHub API подтвердил обязательный PR, применение защиты к администраторам, squash как единственный метод слияния и строгую проверку `checked-main-required` от GitHub Actions (ID приложения `15368`). Принудительное обновление и удаление `main` выключены. Все три workflow зарегистрированы и активны. Запусков CI на момент приёмки настроек — 0.

## Первый прогон матрицы

2026-12-09 (Europe/Minsk). Во всех сценариях удалённая `main` осталась на `3d4b0c7d2f5266d7bd4400994932761acc1b32f1`. Четыре отрицательных PR открыты для проверки правил слияния.

| PR | Проверяемый head | Свидетельство CI | Наблюдение |
|---|---|---|---|
| [#1](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/1) | `8aeff6cdbdce9741b0ea1ee95e349e20a2ab6793` | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48265374973) | Все обязательные jobs успешны на текущей ревизии |
| [#2](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/2) | `25e861dfd03a76e884080bf04a8d3194d19eeb27` | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48264232052) | Job suite упал, обязательная проверка отклонила PR |
| [#3](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/3) | `27bb8a064ab4e8c986924ac179c0048ebf0f9cd4` | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48264238622) | Job suite пропущен, обязательная проверка отклонила PR |
| [#4](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/4) | `0001e050b66a4f40da9b398ae0985fad6bf70ef6` | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48264250034) | Job suite завершился без подтверждённого SHA, обязательная проверка отклонила PR |
| [#5](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/5) | `4ce2d6e7ae1f43d58c61e9edf9d2fc2e80d0b4e2` | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48264258294) | Прежний SHA проверен успешно, новый SHA без результата заблокирован |

Тестовые `staging-*` и `deploy-*` остановились до сборки: `actions/checkout` оставлял runner ссылку на коммит, поэтому валидатор не видел аннотацию, хотя опубликованный Git ref указывал на tag object. Отрицательные теги также остановились до сборки; первая остановка мешала проверить каждую причину отдельно. [Первый staging](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48263988508), [первый deploy](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48264014026).

[Ручное продвижение](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48264704267) из прогона без успешного staging заблокировано до загрузки артефакта.

## Исправление релизного пилота

Workflow явно получает удалённую `main` и исходные объекты тегов в отдельное пространство refs. Валидатор использует его для сверки SHA и конфликта версий. Staging применяет синтетический сбой только к точной версии `v10`. Пилот использует публичный origin; для адаптации шаблона к private origin потребуется авторизация чтения refs.

Codex выявил зависимость маркера от перевода строки и пробел в проверке пространства тегов. Маркер сравнивается с версией, полученной из проверенного тега. Проверка сценария удаляет локальную копию тега-конфликта и получает исходный объект отдельным fetch. Дополнительно подтверждено, что `refs/tags` остаётся без локальной копии после fetch. Четыре shell-проверки маркера, YAML, Ruff, mypy, 28 целевых и 219 общих тестов прошли. Проверка Claude и итоговый статус остаются непроверенными.

На `8aeff6cdbdce9741b0ea1ee95e349e20a2ab6793` обязательный CI успешен. Следующий шаг — отдельно согласованное squash-слияние [PR #1](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/1) в `main` пилота. После него исправленный релизный workflow проверяется на SHA слияния.

## Слияние и повтор релизной матрицы

2026-12-09 (Europe/Minsk). [PR № 1](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/1) слит методом squash на проверенном head `8aeff6cdbdce9741b0ea1ee95e349e20a2ab6793`. Новый коммит `main` — `5aefb78483d0388815f8e13349bed15758073a03`. Его единственный родитель — `3d4b0c7d2f5266d7bd4400994932761acc1b32f1`. Дерево совпало с проверенным head. В чистой локальной копии `main` обновлена fast-forward с `3d4b0c7d2f5266d7bd4400994932761acc1b32f1` до `5aefb78483d0388815f8e13349bed15758073a03`. Команды Ruff и mypy и 28 тестов прошли на итоговом SHA.

| Сценарий | Фактический исход |
|---|---|
| [Корректный staging v5](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266322776) и [корректный deploy v6](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266360222) | Сверка тега, полный прогон и сборка прошли. Staging остановился на чтении распакованного файла. Автоматическое продвижение пропущено. |
| [Нет SHA в аннотации](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266399361), [SHA отличается](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266476656) | Валидатор показал ожидаемое и фактическое значение. Сборка не началась. |
| [Коммит вне истории main](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266437613) | Валидатор указал оба SHA. Сборка не началась. |
| [Повтор номера v7](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266550290) | Валидатор указал конфликтующий тег второго типа. Сборка не началась. |
| [Deploy v10](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266515175) и [ручное продвижение](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48266618256) | Staging остановился до проверки синтетического маркера, автоматическое продвижение пропущено, ручное продвижение остановилось до загрузки артефакта. Сценарий отказа именно по маркеру ещё предстоит. |

## Исправление распаковки артефактов

Из успешного шага сборки скачан синтетический артефакт `16264109093`. Файл `payload.txt` содержит ровно SHA целевого коммита с согласованным префиксом. SHA-256 файла — `f9a22cfc7dd2309ec959891e59f09fec01de03c34f54bd817abdf238bcac8138`.

Журнал staging показал отсутствие `artifact/payload.txt`. Закреплённый action при выборе по `artifact-ids` использует вложенный каталог с именем артефакта; параметр `merge-multiple` меняет расположение файлов. [Исходный код закреплённого action](https://github.com/actions/download-artifact/blob/d3f86a106a0bac45b974a628896c90dbdf5c8093/src/download-artifact.ts#L158-L166)

В `release.yml` и `promote.yml` вывод по точному ID теперь распаковывается непосредственно в согласованный каталог. Перед staging проверяется, что исходный ID числовой. Сверки SHA, содержимого, digest и подтверждения staging сохранены. После положительных сценариев `v11` и `v12` для управляемого отказа staging зарезервирован `v13`.

Ruff, mypy, 28 локальных тестов, синтаксис YAML и shell-проверки прошли. Codex сверил три места загрузки, проверки ID, digest и успешного staging, замечаний к исправлению не осталось. Проверка Claude и итоговый статус — непроверенные. [PR № 6](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/6), head `6d5b609a763c7f01c3eeeb085893d778fa9d3d3d`.

Обязательный [check GitHub](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48267249171/job/148176028649) прошёл на указанном head. Общий pytest повторно подтвердил 219 тестов.

## Сквозной повтор после исправления распаковки

2026-12-09 (Europe/Minsk). [PR № 6](https://github.com/OctaDim/harness-checked-main-route-pilot/pull/6) слит через squash на head `6d5b609a763c7f01c3eeeb085893d778fa9d3d3d` после [обязательного CI](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48267249171/job/148176028649). Результат — один коммит `303d2fc0d5275d818bd3a09e1e6318e38931d749` с родителем `5aefb78483d0388815f8e13349bed15758073a03` и деревом проверенного head. В чистой проверочной копии локальная `main` обновлена fast-forward с `5aefb78483d0388815f8e13349bed15758073a03` до `303d2fc0d5275d818bd3a09e1e6318e38931d749`. Ruff, mypy и 28 локальных сценариев пройдены на этом SHA.

| Сценарий | Свидетельство | Результат |
|---|---|---|
| `staging-*` v11 | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268081404) | Проверенный артефакт доставлен в staging. Автоматическое продвижение пропущено. |
| `deploy-*` v12 | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268117179) | После staging в тестовую цель продвинут тот же артефакт с теми же ID и SHA-256. |
| `deploy-*` v13 с маркером | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268154460) | Build прошёл. Staging показал управляемый сбой, продвижение пропущено. |
| Отсутствует SHA в аннотации | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268191268) | Сборка остановлена: аннотация не содержит ожидаемого SHA. |
| SHA аннотации отличается | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268225122) | Сборка остановлена после сравнения ожидаемого и фактического SHA. |
| Цель тега вне истории main | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268264000) | Сборка остановлена с указанием обоих SHA. |
| Номер занят другим типом тега | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268299801) | Сборка остановлена с именем конфликтующего тега. |
| Ручное продвижение с успешным staging | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268184726) | Доставлен исходный артефакт v11. SHA, ID и SHA-256 совпали с квитанцией staging. |
| Ручное продвижение после падения staging | [Прогон](https://github.com/OctaDim/harness-checked-main-route-pilot/actions/runs/48268292600) | Остановлено до обоих шагов скачивания. |

Артефакт v11 — `16266150851`. Артефакт v12 — `16265053610`. У обоих проверен SHA-256 содержимого `c3a2cfc17c771e4b1fa1a9fa99924c25855d17a93bdf8f42771fd2eaefe4bdca`. Для v12 staging и автоматическое продвижение использовали ID v12. Ручное продвижение использовало ID из квитанции v11. Сверены записи GitHub, фактические байты синтетических файлов и журналы этапов продвижения.

Сквозные сценарии проверены на публичном синтетическом стенде. Для каждого прикладного проекта отдельно согласуются инфраструктура, среды и обязательные команды. Дальнейший шаг — решение о публикации [точной редакции четырёх скиллов](publication-version.md).
