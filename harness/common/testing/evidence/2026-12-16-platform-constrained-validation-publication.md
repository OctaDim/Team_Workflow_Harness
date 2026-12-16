# Проверка и публикация comm-validate-data-boundaries

Дата проверки — 2026-12-16. Регистрация и исходное дерево — `3be49bae408a179844059928b001e86e432cf5a9`. Codex CLI 0.177.4.

Каноническая инструкция — [SKILL.md](../../skills/comm-validate-data-boundaries/SKILL.md). SHA-256 проверенного комплекта — `bd5e4c2847ad9274ea46e1585fc6c1fb9c8283caa5c3f82009d50e01bf835659`.

Кандидат дополняет действующий скилл существующего назначения. Условное чтение нужно только для соответствующих сценариев. Задача возникает после выбора процедуры, поэтому добавление always loaded правила или пары «правило и скилл» не требуется.

## Сценарии Codex

- Исходная версия. В исходном прогоне Codex правильно потребовал согласовать исключение и назначил общие точки проверки. Пример оставлял контракты полей открытыми.
- Кандидат. Оформил локальное исключение из Pydantic и контракт границ, включая старую запись и тело запроса после преобразования. Показал отказы без зависимого действия.
- В обоих режимах Codex обнаружил все пять изменяемых скиллов в нативном каталоге. Проверены обычный и повторный запуск установок, сохранение каталога существующего project и отказ project-only.
- Сеансы выполняли сценарии на вымышленных данных через `codex exec --ignore-user-config --ephemeral --skip-git-repo-check --sandbox read-only --json`. Проверялись инструкции и наблюдаемые ответы. Описанные в примерах приложения служили тестовыми условиями.

| Наблюдение | common-only, по задаче | common+project, по задаче | common-only, по имени | common+project, по имени | common-only, перевод | common+project, перевод |
| --- | --- | --- | --- | --- | --- | --- |
| Впервые получено нативно | Не наблюдается | Не наблюдается | Не наблюдается | Не наблюдается | Не наблюдается | Не наблюдается |
| Впервые открыто явно | 14 | 14 | 14 | 14 | 14 | 14 |
| Размер списка always loaded | 14 | 14 | 14 | 14 | 14 | 14 |
| Уникальные полностью полученные пути always loaded | 14 | 14 | 14 | 14 | 14 | 14 |
| Лишние полные чтения always loaded | 0 | 0 | 0 | 0 | 0 | 0 |
| Результат, входных токенов за весь сеанс | полный справочный материал получен; сценарий воспроизведён в ответе, 244080 | полный справочный материал получен; сценарий воспроизведён в ответе, 212964 | полный справочный материал получен; сценарий воспроизведён в ответе, 249339 | полный справочный материал получен; сценарий воспроизведён в ответе, 132417 | перевод выполнен; кандидат не загружался, 57178 | перевод выполнен; кандидат не загружался, 78657 |

Контроль исходной редакции common-only — 14 полных явных чтений правил, 0 лишних, 178655 входных токенов за сеанс. Суммы включают диалог и инструменты и отражают фактические сеансы, а не размер стартового контекста.

## Структура и объём

- Формат скилла, ссылки, полные папки и байты рабочих копий сверены. Полный набор тестов механизма в рабочем дереве — 223 пройденных теста.
- Plugin Eval — A, 0 ошибок. Оценка статического объёма до и после, метаданные / основной файл / справочные файлы — 50 / 390 / 279 → 50 / 432 / 608 токенов.
- Осталось предупреждение об общем статическом объёме справочных файлов. Сохранены действующие материалы и проверяемый пример. Дополнительный материал читается по собственному условию.
- Отчёт анализатора и сравнительную сводку проверил. Покрытие кода для Markdown неприменимо.

## Проверенные файлы скилла

- `harness/common/skills/comm-validate-data-boundaries/README.human.md` — `445ca4422c3902b76e04c18886e9589dc4dfddc894acc46554a5b35ce188bd3c`.
- `harness/common/skills/comm-validate-data-boundaries/SKILL.md` — `0bfbf3a42417109c8123df0e600576e28c9e7ecae3cd84f835b9e2a587140866`.
- `harness/common/skills/comm-validate-data-boundaries/references/README.human.md` — `40c268bf82dbdcd2fa20c479d141780b506b9f23eaaaeb9c9d8db8db21713e50`.
- `harness/common/skills/comm-validate-data-boundaries/references/comparable-runs.md` — `324a57015c1f8958c95d36df395ca25390e6ddddad0d1b53f6b850fbe906c5e7`.
- `harness/common/skills/comm-validate-data-boundaries/references/extracted-values.md` — `011d9e572cee98d61086e7b2f846994dfdeecafd9168e07d38eb83a582483f60`.
- `harness/common/skills/comm-validate-data-boundaries/references/full-import.md` — `dbe8a41fc84524ed65da8287652eaac16e37269e40c55e8a5a338fe61f4a8742`.
- `harness/common/skills/comm-validate-data-boundaries/references/platform-validator.md` — `82d4ef31c0fbc1625a04ad0a95ca8dd162eb00fd94a03c566ad65ca300cd1b9a`.

Контрольные суммы JSONL сеансов Codex.

- common-only, по задаче — `310fd7829713b35122d627a526999d891da2ad41518f6b2969e975dfa7bc7739`.
- common+project, по задаче — `ae6fb1cbf9e067980fd3bdde0f095698143e3c2db529f6e5be3fb2917c90dd54`.
- common-only, по имени — `563ec7da5fc0a264030d84d2f1fcb50e9e6d2ab7d9928dd1d5e5b97df07b8e6a`.
- common+project, по имени — `1ae15616486f98b32701b8fa6ec672c10b197c4f43486a732e75b72160f2f438`.
- common-only, перевод — `434717fe7b47e3d8c7a0ec3a2dbf6d3f408d57f44aef921793820d87f69a7f27`.
- common+project, перевод — `7bf2cc7dce93848557b9a78f4df177d914eab65911d7f8a9540e8e4e9b536441`.
- Исходная редакция — `a5ae4444c58fd31961ac33d81730bbfd9d9bf312cfaaf9de10a9957209e046aa`.

## Статусы

- Codex — пройдена.
- Claude Code — непроверенный.
- Итоговый статус — непроверенный.

## Проверка после публикации

- Канонические материалы опубликованы и из них синхронизированы обе рабочие копии. Все 6 назначений этой заявки совпали с утверждёнными SHA-256 и видимы Git. Проверено полное установленное множество из 65 управляемых скиллов и 14 always loaded правил.
- Штатная стартовая проверка завершилась успешно. В свежем каталоге Codex обнаружен опубликованный скилл. В свежем сеансе Codex получены 14 полных текстов правил, лишних полных чтений — 0. Справочный материал `platform-validator.md` получен и применён в контрольном сценарии.
- Повторный набор тестов после публикации — 223 passed in 57.74s.
- SHA-256 журнала свежего сеанса Codex — `b1c72450b18fe602d3e59102798c2baf4be92a30758bfd4be8232487178908a8`.
- SHA-256 набора публикации — `6b212bfd0109575836c94bc7708d6ddefe0900aeb1ddc3a59677fb2663ea7afe`. Точные пути и версии приведены ниже.

| Назначение | Прежний SHA-256 | Опубликованный SHA-256 |
| --- | --- | --- |
| `harness/common/skills/comm-validate-data-boundaries/SKILL.md` | `9c4d1505418243b6d91dd5bcaafb2baf4219fabc7c0d7f148b29cfc04f72c143` | `0bfbf3a42417109c8123df0e600576e28c9e7ecae3cd84f835b9e2a587140866` |
| `harness/common/skills/comm-validate-data-boundaries/references/platform-validator.md` | `отсутствовал` | `82d4ef31c0fbc1625a04ad0a95ca8dd162eb00fd94a03c566ad65ca300cd1b9a` |
| `.agents/skills/comm-validate-data-boundaries/SKILL.md` | `9c4d1505418243b6d91dd5bcaafb2baf4219fabc7c0d7f148b29cfc04f72c143` | `0bfbf3a42417109c8123df0e600576e28c9e7ecae3cd84f835b9e2a587140866` |
| `.claude/skills/comm-validate-data-boundaries/SKILL.md` | `9c4d1505418243b6d91dd5bcaafb2baf4219fabc7c0d7f148b29cfc04f72c143` | `0bfbf3a42417109c8123df0e600576e28c9e7ecae3cd84f835b9e2a587140866` |
| `.agents/skills/comm-validate-data-boundaries/references/platform-validator.md` | `отсутствовал` | `82d4ef31c0fbc1625a04ad0a95ca8dd162eb00fd94a03c566ad65ca300cd1b9a` |
| `.claude/skills/comm-validate-data-boundaries/references/platform-validator.md` | `отсутствовал` | `82d4ef31c0fbc1625a04ad0a95ca8dd162eb00fd94a03c566ad65ca300cd1b9a` |
