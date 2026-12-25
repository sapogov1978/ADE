# Graph Report - JEBIGA  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2522 nodes · 7220 edges · 165 communities (133 shown, 32 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 376 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- resources.py
- Ledger
- jebiga.py
- interview.py
- question
- project_trial.py
- sys
- Registry
- plan.py
- manage_staff
- json
- _api.py
- governance.py
- finance_score.py
- qualification.py
- workspace.py
- Effectiveness
- TestService
- teams.py
- text
- checked
- digest
- __init__.py
- build_release.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- metering.py
- effectiveness.py
- runtime.md
- ManagementTests
- TestQualification
- RegistryTests
- monitor.py
- argparse
- TestWorkspace
- TestSelection
- TestBudget
- employees.py
- audit.py
- README.md
- TestSelection
- manifest.json
- AdapterTests
- TestPublications
- PackageTests
- interview_benchmark.py
- Модуль управления
- ProviderTests
- StaffMethods
- CONCEPT.md
- ChatTests
- FinanceTests
- ServiceReviewTests
- ollama.py
- interface
- TestBuildRelease
- Team
- service_score.py
- TestAuditRules
- profiles
- pathlib
- runtime.py
- test_facts.py
- Кадровая служба команды
- Работа с JEBIGA
- .staff
- connections.py
- Как работает JEBIGA
- context
- counts
- adapter_catalog.py
- model_catalog.py
- Как JEBIGA проверяет факты
- Разработка JEBIGA
- Методологии
- Как включить сверку
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как подключить свой модуль правил
- Project
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- blocked
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Что получилось на каждом этапе
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- TestAudit
- Реестр моделей и тарифов
- agent_brief
- vault.py
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- method_sources.py
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Все 75 сценариев
- Как команда управляет проектом
- JEBIGA-NNN
- Как подключить модель сотруднику
- management_methods
- Журнал изменений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0005. Границы Core, общая память и обмен данными
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- ADR-0030. Выбор моделей по плану работ и учёт расходов
- Источники методик JEBIGA
- Стоит ли проводить мастерскую на фестивале
- ProportionalTests
- gemini.py
- 0007-provider-connections.md
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- method
- proof
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- Как финансовая команда проверяет решение
- TestComposition
- publications.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- ADR-0028. Совместная оценка участия исполнителя
- ADR-0029. Обязательные методики профиля и проверка финансовых решений
- comparison.py
- finance
- plan/README.md
- Как испытать независимого аудитора
- chat-start.md
- amount
- describe
- budget.py
- decision
- Управление проектом
- fact_checking
- Как подготовить подбор
- team_catalog
- Как проверить утверждение
- expected
- install.py
- Как собрать документы проекта
- FinanceScoreTests
- Подбор нескольких сотрудников
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- Что меняют инструкции специалиста JEBIGA
- Как проверить опыт
- Независимый аудит проекта
- Независимая проверка расчётов
- language_prompt.py
- Как проходит интервью

## God Nodes (most connected - your core abstractions)
1. `checked()` - 111 edges
2. `digest()` - 87 edges
3. `text()` - 86 edges
4. `method()` - 73 edges
5. `TestReleases` - 63 edges
6. `profiles()` - 53 edges
7. `proof()` - 48 edges
8. `amount()` - 39 edges
9. `manage_staff()` - 37 edges
10. `check_path()` - 37 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `2. Зарегистрируйте утверждение` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/facts.md → tests/test_knowledge.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Как проверить актуальность записи` --references--> `memory()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/staffing.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (165 total, 32 thin omitted)

### Community 1 - "resources.py"
Cohesion: 0.17
Nodes (21): auto(), clock(), codex_models(), configs(), deadline(), diff(), expired(), identity() (+13 more)

### Community 2 - "Ledger"
Cohesion: 0.22
Nodes (3): Ledger, quantities(), manage_budget()

### Community 3 - "jebiga.py"
Cohesion: 0.11
Nodes (46): add_roles(), assign(), assignment_lock(), check_conflicts(), current_catalog(), describe(), execute(), extend_task() (+38 more)

### Community 4 - "interview.py"
Cohesion: 0.05
Nodes (75): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), active(), attachments(), changed_files() (+67 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (34): 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись, Интервью JEBIGA (+26 more)

### Community 6 - "project_trial.py"
Cohesion: 0.09
Nodes (21): Зачем нужна контрольная программа, aggregate(), demo(), demo_week(), diff(), evaluate(), markdown(), material_names() (+13 more)

### Community 7 - "sys"
Cohesion: 0.09
Nodes (6): handle(), handle(), settings(), add_catalog(), build(), snapshot()

### Community 8 - "Registry"
Cohesion: 0.10
Nodes (5): Registry, failures(), Requirements, visit(), basis()

### Community 9 - "plan.py"
Cohesion: 0.19
Nodes (20): experiment(), current_files(), day(), review(), source(), submit(), verdict(), assemble() (+12 more)

### Community 10 - "manage_staff"
Cohesion: 0.12
Nodes (12): install(), Directory, check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff() (+4 more)

### Community 11 - "json"
Cohesion: 0.10
Nodes (3): method_report(), reviewed(), TestPricing

### Community 12 - "_api.py"
Cohesion: 0.22
Nodes (7): chat_answer(), chat_request(), exchange(), serve(), build(), handle(), build()

### Community 13 - "governance.py"
Cohesion: 0.16
Nodes (28): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+20 more)

### Community 14 - "finance_score.py"
Cohesion: 0.14
Nodes (19): Как проверить расчёты, Помогает ли постоянная финансовая команда точнее считать цены?, Почему в заказе P28 выбрали 1554 при лимите 1555, Проверка по заказам, Расход токенов и время вызовов, Сколько заказов рассчитали верно, batches(), call_id() (+11 more)

### Community 15 - "qualification.py"
Cohesion: 0.11
Nodes (25): instructions(), guide(), check_conditions(), gate(), guard(), open_claim(), participant(), require_refs() (+17 more)

### Community 16 - "workspace.py"
Cohesion: 0.15
Nodes (24): Выполнение, Как передать результат, publish(), analyse(), Basis, database(), delivery(), entry() (+16 more)

### Community 17 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 18 - "TestService"
Cohesion: 0.13
Nodes (9): run(), page(), proposal(), TestChanges, fetch(), fetch(), fetch(), TestService (+1 more)

### Community 19 - "teams.py"
Cohesion: 0.11
Nodes (24): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+16 more)

### Community 20 - "text"
Cohesion: 0.18
Nodes (18): review_result(), text(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 21 - "checked"
Cohesion: 0.18
Nodes (29): Как задать главы, Заявка и решение, append(), history(), accept(), brief(), exam(), examine() (+21 more)

### Community 22 - "digest"
Cohesion: 0.12
Nodes (21): apply(), check(), encode(), fields(), propose(), render(), resolve(), revise() (+13 more)

### Community 23 - "__init__.py"
Cohesion: 0.15
Nodes (21): load(), prepare(), proposal(), run(), before_brief(), before_result(), dispatch(), prepare_run() (+13 more)

### Community 24 - "build_release.py"
Cohesion: 0.24
Nodes (12): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_chat(), build_components(), build_core() (+4 more)

### Community 27 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 28 - "metering.py"
Cohesion: 0.20
Nodes (15): fields(), history(), load(), price(), record(), settle(), unique(), alternative() (+7 more)

### Community 29 - "effectiveness.py"
Cohesion: 0.21
Nodes (16): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+8 more)

### Community 30 - "runtime.md"
Cohesion: 0.12
Nodes (16): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, Выбор команды, Работа с задачей в чате, Две области памяти, Как проверить основание перед действием (+8 more)

### Community 32 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 33 - "RegistryTests"
Cohesion: 0.16
Nodes (5): args(), fixture(), RegistryTests, reply(), invoke()

### Community 34 - "monitor.py"
Cohesion: 0.14
Nodes (4): Document, download(), public(), Redirect

### Community 35 - "argparse"
Cohesion: 0.18
Nodes (10): main(), packages(), render(), briefs(), digest(), main(), observe(), prompt() (+2 more)

### Community 39 - "employees.py"
Cohesion: 0.15
Nodes (15): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+7 more)

### Community 40 - "audit.py"
Cohesion: 0.20
Nodes (13): Как менеджер и кадровая служба оценивают участие, check_report(), current(), decide(), finish(), gate(), materials(), prepare() (+5 more)

### Community 41 - "README.md"
Cohesion: 0.09
Nodes (21): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом, Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа (+13 more)

### Community 43 - "manifest.json"
Cohesion: 0.15
Nodes (12): admission.txt, calls.json, financial_controller-trial.txt, financial_controller.txt, orders.json, pricing_analyst-trial.txt, pricing_analyst.txt, protocol.md (+4 more)

### Community 48 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 49 - "Модуль управления"
Cohesion: 0.22
Nodes (9): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления, independent() (+1 more)

### Community 52 - "CONCEPT.md"
Cohesion: 0.17
Nodes (10): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение, ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина (+2 more)

### Community 55 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 57 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 60 - "service_score.py"
Cohesion: 0.12
Nodes (5): WorkshopTests, compare(), expenses(), grade(), load()

### Community 62 - "profiles"
Cohesion: 0.05
Nodes (40): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+32 more)

### Community 63 - "pathlib"
Cohesion: 0.11
Nodes (3): seed(), ServiceScoreTests, TestFigures

### Community 64 - "runtime.py"
Cohesion: 0.26
Nodes (8): get_key(), describe(), effort(), invoke(), profile(), require_available(), valid_metadata(), verify()

### Community 66 - "test_facts.py"
Cohesion: 0.19
Nodes (12): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+4 more)

### Community 67 - "Кадровая служба команды"
Cohesion: 0.15
Nodes (13): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+5 more)

### Community 68 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 70 - "connections.py"
Cohesion: 0.26
Nodes (14): discover(), entry(), builtin(), credential_state(), discover(), environment(), local_models(), matches() (+6 more)

### Community 71 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 72 - "context"
Cohesion: 0.10
Nodes (25): api(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA (+17 more)

### Community 73 - "counts"
Cohesion: 0.23
Nodes (4): counts(), detail(), parse(), parse()

### Community 74 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (7): commands(), load(), manage(), metadata(), path_for(), commands(), commands()

### Community 75 - "model_catalog.py"
Cohesion: 0.32
Nodes (9): account(), claude_capabilities(), direct(), number(), price(), public(), read(), results() (+1 more)

### Community 76 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 77 - "Разработка JEBIGA"
Cohesion: 0.17
Nodes (12): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик (+4 more)

### Community 78 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 79 - "Как включить сверку"
Cohesion: 0.22
Nodes (9): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, receipt() (+1 more)

### Community 80 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 81 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить актуальность записи, Как проверить результат до записи, Как связать решение с памятью (+2 more)

### Community 83 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 84 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 85 - "blocked"
Cohesion: 0.10
Nodes (21): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+13 more)

### Community 86 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 87 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 88 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 89 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 90 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 91 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 92 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 94 - "Реестр моделей и тарифов"
Cohesion: 0.29
Nodes (7): Как читать результат, Обновление и отключение, Одно подключение через OpenRouter, Первый запуск, Подбор команды и стоимость, Прямые подключения, Реестр моделей и тарифов

### Community 95 - "agent_brief"
Cohesion: 0.21
Nodes (22): active_methods(), agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming (+14 more)

### Community 96 - "vault.py"
Cohesion: 0.25
Nodes (6): credentials(), inventory(), settings(), backend(), prompt(), read()

### Community 97 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 98 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 99 - "method_sources.py"
Cohesion: 0.12
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 100 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 101 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 102 - "Все 75 сценариев"
Cohesion: 0.29
Nodes (7): Все 75 сценариев, Вход на выставку перенесли. Можно печатать билеты?, Выставка, Планетарий, Пункт выдачи, Что будет в других проектах, Что показали три учебных проекта

### Community 103 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 104 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 105 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 106 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 107 - "Журнал изменений JEBIGA"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, 2026-12-25, Журнал изменений JEBIGA

### Community 108 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 109 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 110 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 111 - "ADR-0030. Выбор моделей по плану работ и учёт расходов"
Cohesion: 0.33
Nodes (6): ADR-0030. Выбор моделей по плану работ и учёт расходов, Границы решения, Материалы, Причина, Решение, Учёт расходов

### Community 112 - "Источники методик JEBIGA"
Cohesion: 0.33
Nodes (6): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление, Финансы

### Community 113 - "Стоит ли проводить мастерскую на фестивале"
Cohesion: 0.40
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 116 - "0007-provider-connections.md"
Cohesion: 0.18
Nodes (9): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение, ADR-0031. Управление вычислительными ресурсами и жизненным циклом моделей, Последствия, Причина (+1 more)

### Community 117 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 118 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 119 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 120 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 121 - "proof"
Cohesion: 0.19
Nodes (17): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+9 more)

### Community 122 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 123 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 124 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 125 - "Как финансовая команда проверяет решение"
Cohesion: 0.40
Nodes (5): Как проверить повторяемость, Как проходит проверка, Как финансовая команда проверяет решение, Кто входит в команду, Справочник методик

### Community 127 - "publications.py"
Cohesion: 0.25
Nodes (17): display(), block_html(), budget_html(), cards(), cashflow_html(), chapter_html(), e(), percentage() (+9 more)

### Community 128 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 129 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 130 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 131 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 132 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 133 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 134 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 135 - "ADR-0028. Совместная оценка участия исполнителя"
Cohesion: 0.50
Nodes (4): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение

### Community 136 - "ADR-0029. Обязательные методики профиля и проверка финансовых решений"
Cohesion: 0.50
Nodes (4): ADR-0029. Обязательные методики профиля и проверка финансовых решений, Последствия, Причина, Решение

### Community 137 - "comparison.py"
Cohesion: 0.18
Nodes (14): benchmark(), discover(), evidence(), explain(), fingerprint(), score(), validate_evidence(), rate() (+6 more)

### Community 138 - "finance"
Cohesion: 0.12
Nodes (17): finance, Безубыточность и запас прочности, Платёжный календарь и перенос остатков, Базовая смета и прогноз до завершения, Простой и дисконтированный срок окупаемости, Чистая приведённая стоимость проекта, Финансовая модель по факторам объёма и цены, План и факт при разном объёме работ (+9 more)

### Community 139 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 140 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 144 - "amount"
Cohesion: 0.19
Nodes (10): 6. Ведущий сверяет расходы, amount(), describe_choice(), objective(), aggregate(), charge(), economy(), normalize() (+2 more)

### Community 145 - "describe"
Cohesion: 0.20
Nodes (14): describe(), audit, coordination, engineering, execution, marketing, methodology, planning (+6 more)

### Community 146 - "budget.py"
Cohesion: 0.17
Nodes (9): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+1 more)

### Community 147 - "decision"
Cohesion: 0.20
Nodes (12): Расчёты и поручения, Что спрашивать у заказчика, 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску (+4 more)

### Community 148 - "Управление проектом"
Cohesion: 0.18
Nodes (11): 4. Передайте результаты исследования, Выбор подхода, Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Сборка, Согласование (+3 more)

### Community 149 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 150 - "Как подготовить подбор"
Cohesion: 0.25
Nodes (8): 1. Менеджер определяет работы, 2. Кадровая служба находит доступные модели, 4. Служба получает разрешение и сравнивает варианты, 5. Служба объясняет выбор и оформляет назначения, Где посмотреть обоснование и расходы, Как кадровая служба выбирает модели для команды, Как подготовить подбор, proposals()

### Community 151 - "team_catalog"
Cohesion: 0.28
Nodes (8): catalog(), git(), index(), read_profile(), team_catalog(), local(), read(), register()

### Community 152 - "Как проверить утверждение"
Cohesion: 0.25
Nodes (8): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 3. Получите заключение, ref()

### Community 153 - "expected"
Cohesion: 0.25
Nodes (6): Как добавить методологию, 3. Служба закрепляет тарифы и контрольные случаи, Как получить инструкцию, output(), changes(), expected()

### Community 154 - "install.py"
Cohesion: 0.36
Nodes (4): claude_entry(), install(), module_payload(), payload()

### Community 155 - "Как собрать документы проекта"
Cohesion: 0.29
Nodes (7): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор

### Community 157 - "Подбор нескольких сотрудников"
Cohesion: 0.33
Nodes (6): Как закрыть независимую проверку, Как получить недостающую экспертизу, Как поступить по результатам подбора, Как указать область поиска, От задания к составу, Подбор нескольких сотрудников

### Community 158 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 159 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 160 - "Как проверить опыт"
Cohesion: 0.33
Nodes (6): Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз

### Community 161 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 162 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 164 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **57 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+52 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 763 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `checked` to `Как проверить опыт`, `Кадровая служба команды`, `Работа с JEBIGA`, `context`, `README.md`, `Разработка JEBIGA`, `workspace.py`, `Как подключить свой модуль правил`, `decision`, `Управление проектом`, `blocked`, `digest`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Как проверить утверждение`, `__init__.py`, `Закупки и поддержка клиентов в сравнении с Codex`, `runtime.md`, `Что меняют инструкции специалиста JEBIGA`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _57 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.1349527665317139 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `resources.py`, `Ledger`, `jebiga.py`, `question`, `plan.py`, `manage_staff`, `comparison.py`, `governance.py`, `qualification.py`, `workspace.py`, `amount`, `budget.py`, `teams.py`, `text`, `digest`, `__init__.py`, `team_catalog`, `expected`, `metering.py`, `effectiveness.py`, `monitor.py`, `employees.py`, `audit.py`, `runtime.py`, `connections.py`, `adapter_catalog.py`, `blocked`, `agent_brief`, `proof`, `publications.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10949788263762855 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `method` to `plan.py`, `finance`, `management_methods`, `governance.py`, `qualification.py`, `teams.py`, `fact_checking`, `digest`, `effectiveness.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._