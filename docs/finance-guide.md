# Как финансовая команда проверяет решение

> Открываем мастерскую. Себестоимость заказа составляет 63 у. е. Площадка берёт 10 % от суммы после скидки. Какую цену поставить, чтобы при скидке 10 % сохранить маржу 20 %?

**В этом примере минимальная цена в каталоге составляет 100 у. е.** Покупатель заплатит 90. Площадка удержит 9. После вычета затрат останется 18, то есть 20 % от 90. Расчёт предполагает, что в себестоимость уже включили остальные расходы на заказ.

| Если изменить одно условие | Что изменится |
|---|---|
| Скидка вырастет до 15 % | При прежней цене покупатель заплатит 85. Останется 13,50. Маржа снизится примерно до 15,88 %. |
| Площадка берёт комиссию от цены в каталоге | При исходной скидке комиссия составит 10. Останется 17. Маржа составит примерно 18,89 %. |
| Заказчик спрашивает, сколько будет покупателей | Специалист передаст цену как гипотезу [на проверку спроса](staffing.md#маркетинг-можно-ли-перенести-вывод-на-другие-города). По расходам нельзя определить число продаж. |

Для расчёта цены достаточно специалиста по ценообразованию и независимого контролёра. При изменении скидки они пересчитают показатели. Если поменялся состав затрат, сначала потребуется проверить смету.

## Кто входит в команду

Заказчик описывает цель и сообщает известные условия. Менеджер определяет, какое решение нужно подготовить. Кадровая служба подбирает исполнителей по требованиям к результату. Методики выбирают специалисты. Состав зависит от задачи. Подключение компонента не назначает сразу восемь сотрудников.

| Роль в каталоге | За что отвечает | Что получает заказчик |
|---|---|---|
| [Финансовый директор](../roles/services/jebiga_financial_director.toml) | Сопоставляет текущий вариант с предлагаемыми. Проверяет доступность денег в нужные даты. | Рекомендация, альтернатива и условия пересмотра |
| [Финансовый аналитик](../roles/services/jebiga_financial_analyst.toml) | Сравнивает затраты, загрузку и объём продаж. | Границы выгодного выбора и безубыточности |
| [Специалист по бюджетированию](../roles/services/jebiga_budget_analyst.toml) | Сверяет исходную смету, обязательства, факт и остаток работ. | Прогноз до завершения и причины отклонений |
| [Инвестиционный аналитик](../roles/services/jebiga_investment_analyst.toml) | Проверяет приростные денежные потоки, ставку и сроки. | Чистая приведённая стоимость и срок возврата вложений |
| [Специалист по финансовому моделированию](../roles/services/jebiga_financial_modeler.toml) | Связывает спрос, мощность, цену, затраты и сроки оплаты. | Модель с формулами и календарь поступлений и выплат |
| [Аналитик финансовых рисков](../roles/services/jebiga_financial_risk_analyst.toml) | Проверяет, при каких условиях меняется вывод. | Порог решения, последствия неблагоприятного сценария и срок реакции |
| [Специалист по ценообразованию](../roles/services/jebiga_pricing_analyst.toml) | Восстанавливает базу скидки и комиссии. Различает маржу и наценку. | Цена для заданной маржи и допустимая себестоимость |
| [Финансовый контролёр](../roles/services/jebiga_financial_controller.toml) | Независимо воспроизводит расчёты и проверяет версию исходных данных. | Заключение по конкретной редакции и перечень расхождений |

## Как проходит проверка

1. Менеджер фиксирует решение, период и границы работы. Если вопрос затрагивает несколько областей, финансовый директор согласует общие допущения с исполнителями.
2. Кадровая служба проверяет действующие допуски, доказательства навыков и доступ к данным. При пробеле она назначает испытание или предлагает замену. Если проверяющего нет, вывод остаётся без подтверждения.
3. Автор и контролёр работают с одними исходными данными. Контролёр сохраняет свой пересчёт до знакомства с ответом автора. Расчёты одного исполнителя нельзя принять по его собственной подписи.
4. JEBIGA сверяет формулы, значения, единицы, цитаты и редакцию заключения. При расхождении автор получает замечания. После исправления контролёр проверяет новую редакцию.
5. Менеджер передаёт результат заказчику. Для [бизнес-плана](../.agents/skills/jebiga/references/publications.md) команда оформляет проверенные цифры в главе документа с графиками и ссылками на основания.

Согласование расчёта не меняет [лимит расходов](../.agents/skills/jebiga/references/budget.md). Команда не проводит платежи. При отсутствии исходной ставки она показывает пробел и возможные сценарии. При изменении условий она повторно проверяет вывод. Подтверждённые навыки можно использовать повторно, если условия квалификации сохранились.

## Справочник методик

Для каждой задачи в таблице указан пакет с процедурой, примером, ограничениями и контрольным заданием. Последний столбец ведёт к публикации. В [полном списке источников](method-sources.md#финансы) указано, какие дополнительные материалы использует команда.

| Вопрос проекта | Методика JEBIGA | Источник |
|---|---|---|
| Даёт ли проект преимущество перед текущим вариантом? | [Сравнение вариантов с исходным положением](../components/finance/methods/finance/option_appraisal.methodology) | [HM Treasury · обоснование проекта](https://www.gov.uk/government/publications/guidance-on-developing-business-cases/guidance-on-developing-business-cases-for-projects-and-programmes) |
| Хватит ли свободных денег к дате платежа? | [Проверка достаточности финансирования](../components/finance/methods/finance/funding_gap.methodology) | [business.gov.au · остатки и платежи](https://business.gov.au/finance/cash-flow/set-up-a-cash-flow-statement) |
| Выполнить работу своими силами или заказать? | [Выбор между собственным исполнением и закупкой](../components/finance/methods/finance/relevant_cost.methodology) | [ACCA · затраты, которые зависят от выбора](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/relevant-costs.html) |
| Сколько нужно продать, чтобы покрыть расходы? | [Безубыточность и запас прочности](../components/finance/methods/finance/break_even.methodology) | [ACCA · объём, затраты и прибыль](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/CVP-analysis.html) |
| Хватит ли утверждённой сметы до конца работ? | [Базовая смета и прогноз до завершения](../components/finance/methods/finance/cost_baseline.methodology) | [IPA · оценка стоимости](https://www.gov.uk/government/publications/cost-estimating-guidance/cost-estimating-guidance) |
| Мы потратили больше из-за объёма или изменения затрат на единицу? | [План и факт при разном объёме работ](../components/finance/methods/finance/flexible_budget.methodology) | [OpenStax · гибкий бюджет](https://openstax.org/books/principles-managerial-accounting/pages/7-4-prepare-flexible-budgets) |
| Оправданы ли вложения с учётом времени поступлений? | [Чистая приведённая стоимость проекта](../components/finance/methods/finance/discounted_value.methodology) | [ACCA · оценка инвестиций](https://www.accaglobal.com/uk/en/student/exam-support-resources/fundamentals-exams-study-resources/f9/technical-articles/advanced-investment-appraisal.html) |
| Когда вернутся вложения с учётом стоимости денег? | [Простой и дисконтированный срок окупаемости](../components/finance/methods/finance/discounted_payback.methodology) | [ACCA · сроки окупаемости](https://www.accaglobal.com/ie/en/student/exam-support-resources/foundation-level-study-resources/ffm/ffm-technical-articles/discounted-payback.html) |
| Что изменится, если спрос превысит мощность? | [Финансовая модель по факторам объёма и цены](../components/finance/methods/finance/driver_model.methodology) | [ICAEW · принципы построения моделей](https://www.icaew.com/technical/technology/excel-community/20-principles-for-good-spreadsheet-practice-2024-edition) |
| В какой день поступят деньги за уже выполненную работу? | [Платёжный календарь и перенос остатков](../components/finance/methods/finance/cash_calendar.methodology) | [business.gov.au · движение средств](https://business.gov.au/finance/cash-flow/set-up-a-cash-flow-statement) |
| При каком объёме другой вариант выгоднее? | [Порог смены решения](../components/finance/methods/finance/switching_value.methodology) | [HM Treasury · Green Book](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026) |
| Что произойдёт, если продажи упадут, а оплату задержат? | [Совместное стресс-тестирование денежных потоков](../components/finance/methods/finance/stress_scenarios.methodology) | [HM Treasury · Orange Book](https://www.gov.uk/government/publications/orange-book/the-orange-book-management-of-risk-principles-and-concepts) |
| Какая цена сохранит маржу после всех удержаний? | [Цена с учётом маржи, скидки и комиссии](../components/finance/methods/finance/margin_pricing.methodology) | [Business Queensland · цены и наценки](https://www.business.qld.gov.au/running-business/marketing-sales/marketing/strategy-planning/pricing-products-services) |
| Сколько можно потратить на выпуск и обслуживание? | [Целевая себестоимость за жизненный цикл](../components/finance/methods/finance/target_cost.methodology) | [ACCA · целевая стоимость](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/target-lifestyle.htm.html) |
| Может ли одинаковый итог скрыть пропуск и дубль? | [Сверка операций по первичным данным](../components/finance/methods/finance/ledger_reconciliation.methodology) | [Government Analysis Function · AQuA Book](https://www.gov.uk/guidance/the-aqua-book) |
| Можно ли повторить расчёт и применить его к этой задаче? | [Независимая проверка финансовой модели](../components/finance/methods/finance/model_assurance.methodology) | [HM Treasury · проверка моделей](https://www.gov.uk/government/publications/verification-and-validation-for-the-aqua-book) |

Процедуры и контрольные примеры разработаны для JEBIGA. Ставки, нормативы и сроки из примеров не являются условиями вашего проекта.

## Как проверить повторяемость

Для серии похожих задач сохраняйте состав, версию модели и методики. При повторе меняйте порядок исходных данных и формулировку вопроса. Проверьте, совпадают ли решение, сумма и основание. Затем измените одно существенное условие. Результат должен измениться там, где изменился расчёт.

В [сравнении с Codex](finance-trial/README.md) одна финансовая пара рассчитала цены для 30 заказов. Каждую заявку повторили дословно, затем изменили формулировку. Отчёт показывает точность, повторяемость и расходы на контроль.

[Автоматические тесты](../tests/test_finance.py) проверяют подбор по 16 профилям и приёмку расчёта цены на учебных данных. В них ответы и протоколы задаёт программа. Эти тесты не измеряют качество ответов языковой модели.

[Подключение и команды](../.agents/skills/jebiga/references/finance.md) · [Правила подбора](staffing.md) · [Как обновляются методики](../.agents/skills/jebiga/references/knowledge.md)
