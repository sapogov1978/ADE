# Клиентская разработка

Разработчик клиентской части показывает путь пользователя от ввода до результата. Рецензент воспроизводит его с клавиатуры, при изменении ширины и при отказе сервера. Проверка зависит от затронутых функций.

Например, сообщение об ошибке видно, но после исправления одной строки пропадают остальные данные формы. Для приёмки нужен полный повтор отправки. Кадровая служба отдельно проверяет язык и компетенцию `web_change`.

## Процедуры команды

В первом столбце открывается процедура с источниками. Две последние ссылки ведут на задания автора и проверяющего.

| Процедура | Что должно быть на входе | Результат | Задания |
| --- | --- | --- | --- |
| [Клавиатурный маршрут и фокус](../../components/frontend/methods/frontend/keyboard_path.methodology) | Экран и порядок действий. | Карта фокуса и протокол клавиатуры | [Автор](../../components/frontend/methods/frontend/keyboard_path.toml) · [Проверка](../../components/frontend/methods/frontend/verify_keyboard_path.toml) |
| [Исправление ошибок формы](../../components/frontend/methods/frontend/form_recovery.methodology) | Правила формы и серверные ошибки. | Таблица восстановления формы | [Автор](../../components/frontend/methods/frontend/form_recovery.toml) · [Проверка](../../components/frontend/methods/frontend/verify_form_recovery.toml) |
| [Перестроение интерфейса](../../components/frontend/methods/frontend/layout_reflow.methodology) | Контрольные ширины и длинные подписи. | Набор кадров и доступность действий | [Автор](../../components/frontend/methods/frontend/layout_reflow.toml) · [Проверка](../../components/frontend/methods/frontend/verify_layout_reflow.toml) |

[Инженерная служба](../engineering-guide.md) · [Источники](../method-sources.md#клиентская-разработка) · [Инструкция для команды](../../.agents/skills/jebiga/references/engineering.md)
