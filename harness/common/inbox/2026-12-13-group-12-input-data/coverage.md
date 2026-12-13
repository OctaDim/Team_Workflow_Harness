# Соответствие согласованным требованиям группы 12

| Контракт | Владелец требования | Сценарии проверки |
|---|---|---|
| Границы входа и выхода во всех задачах | [comm-validate-data-boundaries.md](candidate/harness/common/rules/comm-validate-data-boundaries.md) и [SKILL.md](candidate/harness/common/skills/comm-validate-data-boundaries/SKILL.md) | Охват потоков, правильные запрос и ответ, отсутствие поля, неверный тип, нарушение ограничения, строгий формат, недопустимый выход, решение по неясной границе |
| 12.1 Полная замена | [full-import.md](candidate/harness/common/skills/comm-validate-data-boundaries/references/full-import.md) | Корректный пустой итог, неожиданный успешный ответ, неполная загрузка, недоступность |
| 12.2 Подтверждение извлечённого | [extracted-values.md](candidate/harness/common/skills/comm-validate-data-boundaries/references/extracted-values.md) | Утверждена только подтверждённая пара, другой существующий объект, отсутствующее значение, неоднозначность |
| 12.3 Сопоставимость | [comparable-runs.md](candidate/harness/common/skills/comm-validate-data-boundaries/references/comparable-runs.md) | Одинаковые условия, отдельные исправления и регрессии, изменённые входы, справочник и критерий, повтор обоих прогонов |

Один lazy-скилл оставил бы применение обязательного Pydantic на усмотрение поиска по описанию. При исходной проверке Codex разобрал случаи импорта и извлечения без Pydantic, хотя они входят в согласованный охват. Одно стартовое правило удержало бы обязательный охват, но добавило бы в каждый сеанс детали трёх независимых сценариев. Выбран короткий стартовый контракт и один условно загружаемый скилл. Его тематические файлы читаются по работе.

Сверены действующие владельцы. comm-secure-http-integrations отвечает за секреты, отправителей и HTTP, comm-reconcile-applied-data-versions — за состояние применения версий по объектам, comm-assess-project-tests и comm-test-project-behavior — за общую методику проверок. Эти контракты дополняют группу 12. Пересекающихся активных заявок нет.
