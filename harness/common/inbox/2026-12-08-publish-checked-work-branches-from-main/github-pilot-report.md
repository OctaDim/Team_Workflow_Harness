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
