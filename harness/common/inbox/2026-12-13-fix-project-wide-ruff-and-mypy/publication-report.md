# Полные проверки Ruff, mypy и pytest

Дата 13 декабря 2026 года, Europe/Minsk. База регистрации `be74c9aa1ac8c932de02ee4c0f27c48bd2622c47`. Python 3.12.15, Ruff 0.11.13, mypy 1.16.1, pytest 8.4.2. До и после использованы одинаковые версии и область. В итоговую изолированную копию также вошли опубликованные Markdown-файлы группы 16. Python-файлы и настройки её публикацией не затронуты.

## Охват

В корне проекта перечень получен командой `git ls-files -z --cached --others --exclude-standard -- '*.py'`. Дубликаты удалены, исключены деревья INBOX и evidence с кандидатами и историческими снимками. При исходной инвентаризации это 163 и 341 Python-файл соответственно. Игнорируемые окружения не перечислялись Git. За пределами `common` активных Python-файлов нет. Проектных конфигураций Ruff и mypy нет. Для mypy использована явная база пакетов, чтобы модуль пространства имён имел одно имя. Новые исключения и подавления не добавлялись.

```text
harness/common/checks/check_human_guide_search.py
harness/common/checks/ensure_entrypoint_links.py
harness/common/scripts/publish_startup_set.py
harness/common/scripts/run_tests.py
harness/common/testing/tests/conftest.py
harness/common/testing/tests/test_bootstrap_sync.py
harness/common/testing/tests/test_ensure_entrypoint_links.py
harness/common/testing/tests/test_entrypoint_notifications.py
harness/common/testing/tests/test_entrypoint_portability.py
harness/common/testing/tests/test_harness_symlinks.py
harness/common/testing/tests/test_human_guide_reader.py
harness/common/testing/tests/test_plugin_eval_without_human.py
harness/common/testing/tests/test_root_test_discovery.py
harness/common/testing/tests/test_rule_copies.py
harness/common/testing/tests/test_skills_first_knowledge.py
```

## Исходные замечания и исправления

| Файл | Исходные замечания | Исправление |
| --- | --- | --- |
| `test_human_guide_reader.py` | 32 замечания Ruff E701 и E702 | Разнесены выражения и однострочные ветви. AST до и после побайтно совпал в сериализованном виде. |
| `test_plugin_eval_without_human.py` | Ruff F401 и E731 | Удалён неиспользуемый импорт pytest. Локальная функция выдаёт прежние SHA-256 тех же файлов. |
| `test_root_test_discovery.py` | Ruff F401 | Удалён неиспользуемый импорт shutil. |
| `test_rule_copies.py` | Три замечания mypy о необязательном ModuleSpec и загрузчике | Перед чтением и исполнением модуля проверено наличие спецификации и загрузчика. При их отсутствии тест сообщает о невозможности загрузить проверяемый модуль. |

## Итоговые проверки на одном кандидате

| Команда от корня | Охват и результат |
| --- | --- |
| `ruff check --no-cache <15 файлов из перечня>` | 0 замечаний, код 0. До исправления 35 замечаний, код 1. Для фиксации исходных замечаний использован вывод JSON. |
| `mypy --explicit-package-bases --cache-dir <временный каталог> <15 файлов из перечня>` | 0 замечаний, код 0. До исправления три замечания, код 1. |
| `python -B harness/common/scripts/run_tests.py` | 223 из 223, код 0. Штатный сбор с двумя исключениями INBOX. Отключена запись кеша pytest. |

Все четыре файла отдельно разобраны с грамматикой Python 3.9. Codex проверил исходные замечания, кандидат и результаты штатных тестов. Нативные проверки поведения клиентов для тестовых Python-файлов не применяются. Claude Code и итоговый статус — непроверенные.

[request.md](request.md)
