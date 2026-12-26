# Строительство

Для задачи «Построить павильон» менеджер сначала определяет назначение объекта и доступные документы. Специалист по заданию на объект отделяет известные ограничения от вопросов для обследования. Координатор моделей, специалист по объёмам и планировщик нужны при наличии соответствующих задач.

Если владельцу нужна только сверка ведомости, достаточно её автора и независимого рецензента. Например, при совпадении общих площадей два помещения могут иметь перепутанные обозначения. Потребуйте сверку по каждой позиции с привязкой к редакции плана.

Служба готовит и проверяет документы. Она не обследует площадку, не выдаёт разрешения и не подтверждает расчёт несущих конструкций. Состав инженерных изысканий и проектирование конструкций требуют отдельных специалистов.

## Процедуры команды

В первом столбце открывается процедура с источниками. Две последние ссылки ведут на задания автора и проверяющего.

| Процедура | Что должно быть на входе | Результат | Задания |
| --- | --- | --- | --- |
| [Задание на объект и границы обследования](../../components/construction/methods/construction/site_brief.methodology) | Назначение объекта, участок и документы владельца. | Задание на объект и реестр пробелов | [Автор](../../components/construction/methods/construction/site_brief.toml) · [Проверка](../../components/construction/methods/construction/verify_site_brief.toml) |
| [Сверка программы помещений](../../components/construction/methods/construction/space_schedule.methodology) | Ведомость помещений и модель одной редакции. | Ведомость расхождений помещений | [Автор](../../components/construction/methods/construction/space_schedule.toml) · [Проверка](../../components/construction/methods/construction/verify_space_schedule.toml) |
| [IDS. Проверка информационной модели](../../components/construction/methods/construction/model_requirements.methodology) | Требования к данным и образец модели IFC. | Протокол полноты свойств IFC | [Автор](../../components/construction/methods/construction/model_requirements.toml) · [Проверка](../../components/construction/methods/construction/verify_model_requirements.toml) |
| [BCF. Координация разделов проекта](../../components/construction/methods/construction/coordination_issue.methodology) | Две модели, привязки и сведения о версиях. | Реестр координационных замечаний | [Автор](../../components/construction/methods/construction/coordination_issue.toml) · [Проверка](../../components/construction/methods/construction/verify_coordination_issue.toml) |
| [Сверка объёмов по ведомости](../../components/construction/methods/construction/quantity_takeoff.methodology) | Чертежи, правила измерения и ведомость. | Ведомость объёмов с независимым пересчётом | [Автор](../../components/construction/methods/construction/quantity_takeoff.toml) · [Проверка](../../components/construction/methods/construction/verify_quantity_takeoff.toml) |
| [Обратное планирование строительных работ](../../components/construction/methods/construction/work_sequence.methodology) | Согласованная веха, фронты работ и исполнители. | План передач и реестр ограничений | [Автор](../../components/construction/methods/construction/work_sequence.toml) · [Проверка](../../components/construction/methods/construction/verify_work_sequence.toml) |
| [Проверка влияния изменения проекта](../../components/construction/methods/construction/change_impact.methodology) | Старая и новая редакции, перечень связанных работ. | Карта затронутых материалов и согласований | [Автор](../../components/construction/methods/construction/change_impact.toml) · [Проверка](../../components/construction/methods/construction/verify_change_impact.toml) |
| [Проверка комплекта передачи объекта](../../components/construction/methods/construction/asset_handover.methodology) | Перечень оборудования и исполнительные документы. | Опись документов с незакрытыми замечаниями | [Автор](../../components/construction/methods/construction/asset_handover.toml) · [Проверка](../../components/construction/methods/construction/verify_asset_handover.toml) |

[Инженерная служба](../engineering-guide.md) · [Источники](../method-sources.md#строительство) · [Инструкция для команды](../../.agents/skills/jebiga/references/engineering.md)
