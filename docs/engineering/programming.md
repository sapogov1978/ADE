# Программирование по языкам

Кадровая служба проверяет язык отдельно от области реализации. Для задания на браузерный JavaScript укажите `javascript_change` и `web_change`. Для серверного JavaScript нужны `javascript_change` и `server_change`. Сотрудник со знанием только языка не проходит ни один из этих двух подборов.

| Язык | Роль | Что показать на испытании |
| --- | --- | --- |
| C | [jebiga_c](../../roles/engineering/jebiga_c.toml) | Очистка ресурсов при частичном отказе |
| Python | [jebiga_python](../../roles/engineering/jebiga_python.toml) | Закрытие ресурса при отмене |
| Rust | [jebiga_rust](../../roles/engineering/jebiga_rust.toml) | Штатная ошибка без паники |
| Go | [jebiga_go](../../roles/engineering/jebiga_go.toml) | Завершение отправителя после остановки потребителя |
| JavaScript | [jebiga_javascript](../../roles/engineering/jebiga_javascript.toml) | Запоздалый ответ не затёр актуальный |

Для общей процедуры исправления нужен [файл решения](../../examples/engineering/decision.toml). Процедуры отдельных языков уже содержат требование к языку. Для игр также доступны профили [Unity и C#](../../roles/games/jebiga_unity.toml) и [Godot и GDScript](../../roles/games/jebiga_godot.toml).

## Процедуры команды

В первом столбце открывается процедура с источниками. Две последние ссылки ведут на задания автора и проверяющего.

| Процедура | Что должно быть на входе | Результат | Задания |
| --- | --- | --- | --- |
| [Исправление дефекта через падающий тест](../../components/programming/methods/programming/test_first.methodology) | Подтверждённое правило, решение о специализации, предыдущая версия, минимальный пример, соседние случаи и способ локального запуска. | Исправление, неизменный тест и протоколы конечной версии | [Автор](../../components/programming/methods/programming/test_first.toml) · [Проверка](../../components/programming/methods/programming/verify_test_first.toml) |
| [Независимый разбор изменения кода](../../components/programming/methods/programming/change_review.methodology) | Исходная и конечная версии, различия, критерии, затронутые вызовы и протоколы тестов. | Решение по указанной версии и открытые замечания | [Автор](../../components/programming/methods/programming/change_review.toml) · [Проверка](../../components/programming/methods/programming/verify_change_review.toml) |
| [C. Владение памятью](../../components/programming/methods/programming/c_lifetime.methodology) | Контракт функции и пути освобождения. | Протокол управления памятью | [Автор](../../components/programming/methods/programming/c_lifetime.toml) · [Проверка](../../components/programming/methods/programming/verify_c_lifetime.toml) |
| [C. Контроль границ и размеров](../../components/programming/methods/programming/c_bounds.methodology) | Единицы длины, типы и предел буфера. | Таблица типов и граничных случаев | [Автор](../../components/programming/methods/programming/c_bounds.toml) · [Проверка](../../components/programming/methods/programming/verify_c_bounds.toml) |
| [Python. Освобождение ресурсов](../../components/programming/methods/programming/py_context.methodology) | Контекстные менеджеры и возможные исключения. | Протокол выхода из контекста | [Автор](../../components/programming/methods/programming/py_context.toml) · [Проверка](../../components/programming/methods/programming/verify_py_context.toml) |
| [Python. Отмена асинхронной задачи](../../components/programming/methods/programming/py_cancel.methodology) | Задачи, точки ожидания и владельцы. | Трасса завершения задач Python | [Автор](../../components/programming/methods/programming/py_cancel.toml) · [Проверка](../../components/programming/methods/programming/verify_py_cancel.toml) |
| [Rust. Восстановимые ошибки](../../components/programming/methods/programming/rust_result.methodology) | Сигнатура, типы ошибок и заимствования. | Матрица исходов Result | [Автор](../../components/programming/methods/programming/rust_result.toml) · [Проверка](../../components/programming/methods/programming/verify_rust_result.toml) |
| [Rust. Совместимость возможностей Cargo](../../components/programming/methods/programming/rust_features.methodology) | Манифест и заявленные конфигурации. | Матрица сборок Cargo | [Автор](../../components/programming/methods/programming/rust_features.toml) · [Проверка](../../components/programming/methods/programming/verify_rust_features.toml) |
| [Go. Завершение конвейера](../../components/programming/methods/programming/go_cancel.methodology) | Горутины, каналы и условие остановки. | Протокол отмены конвейера Go | [Автор](../../components/programming/methods/programming/go_cancel.toml) · [Проверка](../../components/programming/methods/programming/verify_go_cancel.toml) |
| [Go. Проверка конкурентного состояния](../../components/programming/methods/programming/go_shared.methodology) | Общее состояние и операции доступа. | Трасса конкурентного теста Go | [Автор](../../components/programming/methods/programming/go_shared.toml) · [Проверка](../../components/programming/methods/programming/verify_go_shared.toml) |
| [JavaScript. Конкурирующие запросы](../../components/programming/methods/programming/js_async.methodology) | Обещания и правило актуальности ответа. | Протокол порядка завершения JavaScript | [Автор](../../components/programming/methods/programming/js_async.toml) · [Проверка](../../components/programming/methods/programming/verify_js_async.toml) |
| [JavaScript. Время жизни подписки](../../components/programming/methods/programming/js_events.methodology) | Регистрация обработчиков и цикл владельца. | Протокол жизненного цикла подписок | [Автор](../../components/programming/methods/programming/js_events.toml) · [Проверка](../../components/programming/methods/programming/verify_js_events.toml) |

[Инженерная служба](../engineering-guide.md) · [Источники](../method-sources.md#программирование-по-языкам) · [Инструкция для команды](../../.agents/skills/jebiga/references/engineering.md)
