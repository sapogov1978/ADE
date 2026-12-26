# Тестирование программ

Тестировщик начинает с ожидаемого результата и риска. Стратег тестирования проверяет полноту набора и основания для исключений. При противоречии требований вопрос возвращается владельцу правила.

Для лимита группы подойдут граничные значения. При зависимости от статуса брони добавьте переходы. Если результат зависит ещё и от типа билета, рассмотрите таблицу решений. Для независимых сочетаний устройств доступно попарное покрытие.

## Процедуры команды

В первом столбце открывается процедура с источниками. Две последние ссылки ведут на задания автора и проверяющего.

| Процедура | Что должно быть на входе | Результат | Задания |
| --- | --- | --- | --- |
| [Классы эквивалентности и анализ граничных значений](../../components/quality/methods/quality/boundary_analysis.methodology) | Спецификация интервала, точность, правила округления, единицы, допустимые исключения и сборка для проверки. | Карта покрытия границ и протокол проверки | [Автор](../../components/quality/methods/quality/boundary_analysis.toml) · [Проверка](../../components/quality/methods/quality/verify_boundary_analysis.toml) |
| [Тестирование по таблице решений](../../components/quality/methods/quality/decision_table.methodology) | Условия и результаты правила. | Таблица решений и покрытие правил | [Автор](../../components/quality/methods/quality/decision_table.toml) · [Проверка](../../components/quality/methods/quality/verify_decision_table.toml) |
| [Тестирование переходов состояний](../../components/quality/methods/quality/state_paths.methodology) | Состояния, события и запрещённые переходы. | Покрытие переходов и минимальный путь | [Автор](../../components/quality/methods/quality/state_paths.toml) · [Проверка](../../components/quality/methods/quality/verify_state_paths.toml) |
| [Попарное тестирование](../../components/quality/methods/quality/pair_coverage.methodology) | Факторы, значения и ограничения сочетаний. | Матрица проверенных сочетаний | [Автор](../../components/quality/methods/quality/pair_coverage.toml) · [Проверка](../../components/quality/methods/quality/verify_pair_coverage.toml) |

[Инженерная служба](../engineering-guide.md) · [Источники](../method-sources.md#тестирование-программ) · [Инструкция для команды](../../.agents/skills/jebiga/references/engineering.md)
