# Серверная разработка

Разработчик серверной части показывает состояние данных до и после операции. Рецензент повторяет запрос и проверяет эффект на стороне клиента и в хранилище.

Например, клиент не получил ответ на создание заказа. При повторе сервер вернул успех. Рецензент должен проверить количество созданных заказов. Для изменения кода нужны язык и компетенция `server_change`. Для проверки контракта по сохранённым запросам достаточно знания интерфейса и процедуры.

## Процедуры команды

В первом столбце открывается процедура с источниками. Две последние ссылки ведут на задания автора и проверяющего.

| Процедура | Что должно быть на входе | Результат | Задания |
| --- | --- | --- | --- |
| [Проверка совместимости по контракту потребителя](../../components/backend/methods/backend/consumer_contract.methodology) | Клиент поддерживаемой версии, используемые поля, тест взаимодействия, две сборки поставщика и изолированные данные. | Заключение о совместимости с указанием границ проверки | [Автор](../../components/backend/methods/backend/consumer_contract.toml) · [Проверка](../../components/backend/methods/backend/verify_consumer_contract.toml) |
| [Повторяемость запроса](../../components/backend/methods/backend/request_repeat.methodology) | Контракт операции и ключ запроса. | Протокол однократного эффекта | [Автор](../../components/backend/methods/backend/request_repeat.toml) · [Проверка](../../components/backend/methods/backend/verify_request_repeat.toml) |
| [Проверка постраничной выдачи](../../components/backend/methods/backend/page_cursor.methodology) | Порядок выдачи и семантика курсора. | Покрытие последовательности страниц | [Автор](../../components/backend/methods/backend/page_cursor.toml) · [Проверка](../../components/backend/methods/backend/verify_page_cursor.toml) |
| [Ограничение длительности вызова](../../components/backend/methods/backend/service_deadline.methodology) | Общий срок операции и цепочка зависимостей. | Трасса отмены по зависимостям | [Автор](../../components/backend/methods/backend/service_deadline.toml) · [Проверка](../../components/backend/methods/backend/verify_service_deadline.toml) |

[Инженерная служба](../engineering-guide.md) · [Источники](../method-sources.md#серверная-разработка) · [Инструкция для команды](../../.agents/skills/jebiga/references/engineering.md)
