# Graph Report - JEBIGA  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2513 nodes · 7202 edges · 159 communities (129 shown, 30 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 374 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- resources.py
- checked
- re
- question
- Registry
- json
- __init__.py
- _api.py
- qualification.py
- profiles
- metering.py
- management_methods
- sys
- Effectiveness
- TestService
- problem
- governance.py
- workspace.py
- run
- build_release.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- Ledger
- monitor.py
- manage_staff
- publications.py
- digest
- ManagementTests
- TestQualification
- effectiveness.py
- text
- role_comparison.py
- method_sources.py
- interview_benchmark.py
- TestWorkspace
- context
- Управление проектом
- proof
- TestSelection
- finance_score.py
- project_trial.py
- TestBudget
- decision
- teams.py
- RegistryTests
- audit.py
- TestSelection
- pathlib
- manifest.json
- AdapterTests
- TestPublications
- PackageTests
- Модуль управления
- ProviderTests
- StaffMethods
- agent_brief
- method
- ChatTests
- FinanceTests
- ServiceReviewTests
- finance
- interface
- TestBuildRelease
- team_catalog
- test_resources.py
- test_verification.py
- page
- README.md
- brief
- connections.py
- Разработка JEBIGA
- Работа с JEBIGA
- Как проверить утверждение
- main
- domain
- amount
- .staff
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- continuity/README.md
- runtime.py
- describe
- test_facts.py
- Как работает JEBIGA
- 0030-model-selection.md
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- AnalysisTests
- Как подготовить подбор
- model_catalog.py
- adapter_catalog.py
- Как подключить свой модуль правил
- Сотрудники проекта и назначения в команду
- Справочник подключений JEBIGA
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- fact_checking
- TestAudit
- Как создать и подключить свой адаптер
- Кадровая служба команды
- Реестр моделей и тарифов
- Как включить сверку
- Работа с репозиторием JEBIGA
- Журнал изменений JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Все 75 сценариев
- Как команда управляет проектом
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- selection.py
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0003. Модель компетенций и квалификационных требований
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- Что меняют инструкции специалиста JEBIGA
- Что получилось на каждом этапе
- Источники методик JEBIGA
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- ProportionalTests
- language_prompt.py
- ADR-0007. Выбор подключения и доступ к ключам API
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- Как финансовая команда проверяет решение
- TestComposition
- TestAuditRules
- Независимый аудит проекта
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- scope
- ADR-0029. Обязательные методики профиля и проверка финансовых решений
- Team
- Как JEBIGA проверяет факты
- audit/README.md
- chat-start.md
- ADR-0022. Методики кадровой службы
- ADR-0031. Управление вычислительными ресурсами и жизненным циклом моделей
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
9. `check_path()` - 37 edges
10. `manage_staff()` - 37 edges

## Surprising Connections (you probably didn't know these)
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Подключение модели` --references--> `demo()`  [INFERRED]
  .agents/skills/jebiga/references/adapters.md → tools/project_score.py
- `2. Зарегистрируйте утверждение` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/facts.md → tests/test_knowledge.py
- `Границы` --references--> `sources()`  [INFERRED]
  docs/adr/0022-staff-methods.md → .agents/skills/jebiga/scripts/policy/practice.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/staffing.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (159 total, 30 thin omitted)

### Community 1 - "resources.py"
Cohesion: 0.19
Nodes (17): auto(), clock(), codex_models(), configs(), credentials(), diff(), expired(), identity() (+9 more)

### Community 2 - "checked"
Cohesion: 0.16
Nodes (39): active_methods(), add_roles(), assign(), catalog(), check_conflicts(), current_catalog(), describe(), extend_task() (+31 more)

### Community 3 - "re"
Cohesion: 0.05
Nodes (78): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), backend(), prompt(), read() (+70 more)

### Community 4 - "question"
Cohesion: 0.29
Nodes (5): answer(), ask(), feedback(), question(), TestInterview

### Community 5 - "Registry"
Cohesion: 0.08
Nodes (12): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+4 more)

### Community 6 - "json"
Cohesion: 0.11
Nodes (4): handle(), handle(), settings(), method_report()

### Community 7 - "__init__.py"
Cohesion: 0.12
Nodes (23): load(), install(), prepare(), proposal(), run(), gate(), before_brief(), before_result() (+15 more)

### Community 8 - "_api.py"
Cohesion: 0.11
Nodes (12): chat_answer(), chat_request(), counts(), detail(), exchange(), serve(), parse(), build() (+4 more)

### Community 9 - "qualification.py"
Cohesion: 0.08
Nodes (31): commands(), commands(), instructions(), guide(), commands(), commands(), commands(), commands() (+23 more)

### Community 10 - "profiles"
Cohesion: 0.05
Nodes (40): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+32 more)

### Community 11 - "metering.py"
Cohesion: 0.16
Nodes (25): benchmark(), evidence(), explain(), fingerprint(), score(), validate_evidence(), fields(), history() (+17 more)

### Community 12 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 13 - "sys"
Cohesion: 0.12
Nodes (5): invoke(), reviewed(), add_catalog(), build(), snapshot()

### Community 14 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 15 - "TestService"
Cohesion: 0.25
Nodes (3): run(), TestService, next_version()

### Community 16 - "problem"
Cohesion: 0.17
Nodes (13): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+5 more)

### Community 17 - "governance.py"
Cohesion: 0.10
Nodes (36): Расчёты и поручения, portfolio(), positions(), active(), check_basis(), current(), descriptions(), gate() (+28 more)

### Community 18 - "workspace.py"
Cohesion: 0.09
Nodes (35): Выбор команды, Выполнение, Работа с задачей в чате, require_refs(), analyse(), Basis, commands(), entry() (+27 more)

### Community 19 - "run"
Cohesion: 0.29
Nodes (13): process(), run(), run_trial(), sync(), tick(), trial_permission(), read(), watch() (+5 more)

### Community 20 - "build_release.py"
Cohesion: 0.16
Nodes (16): claude_entry(), install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent() (+8 more)

### Community 23 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 24 - "Ledger"
Cohesion: 0.21
Nodes (4): forecast(), Ledger, quantities(), manage_budget()

### Community 25 - "monitor.py"
Cohesion: 0.14
Nodes (6): changes(), Document, download(), excerpt(), public(), Redirect

### Community 26 - "manage_staff"
Cohesion: 0.12
Nodes (12): Directory, latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), alert(), now() (+4 more)

### Community 27 - "publications.py"
Cohesion: 0.25
Nodes (16): block_html(), budget_html(), cards(), cashflow_html(), chapter_html(), e(), percentage(), period_chart() (+8 more)

### Community 28 - "digest"
Cohesion: 0.11
Nodes (32): Как менеджер и кадровая служба оценивают участие, append(), apply(), check(), encode(), fields(), history(), propose() (+24 more)

### Community 30 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 31 - "effectiveness.py"
Cohesion: 0.16
Nodes (20): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Как сопоставить испытание с приёмкой, check_plan(), collect(), criteria(), evidence() (+12 more)

### Community 32 - "text"
Cohesion: 0.14
Nodes (32): experiment(), check_conditions(), current_files(), day(), guard(), open_claim(), participant(), review() (+24 more)

### Community 33 - "role_comparison.py"
Cohesion: 0.27
Nodes (7): briefs(), digest(), main(), observe(), prompt(), report(), seconds()

### Community 34 - "method_sources.py"
Cohesion: 0.09
Nodes (14): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+6 more)

### Community 35 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 36 - "TestWorkspace"
Cohesion: 0.21
Nodes (8): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, TestWorkspace, send()

### Community 37 - "context"
Cohesion: 0.10
Nodes (25): api(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA (+17 more)

### Community 38 - "Управление проектом"
Cohesion: 0.17
Nodes (12): 4. Передайте результаты исследования, Выбор подхода, Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Сборка, Согласование (+4 more)

### Community 39 - "proof"
Cohesion: 0.16
Nodes (21): admission(), binding(), doc_task_keys(), order(), positive(), prepare(), schedule(), transition() (+13 more)

### Community 41 - "finance_score.py"
Cohesion: 0.14
Nodes (20): Как проверить расчёты, Как проходило испытание, Помогает ли постоянная финансовая команда точнее считать цены?, Почему в заказе P28 выбрали 1554 при лимите 1555, Проверка по заказам, Расход токенов и время вызовов, Сколько заказов рассчитали верно, batches() (+12 more)

### Community 42 - "project_trial.py"
Cohesion: 0.06
Nodes (25): 3. Служба закрепляет тарифы и контрольные случаи, Зачем нужна контрольная программа, aggregate(), changes(), demo(), demo_week(), diff(), evaluate() (+17 more)

### Community 44 - "decision"
Cohesion: 0.10
Nodes (26): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+18 more)

### Community 45 - "teams.py"
Cohesion: 0.10
Nodes (25): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+17 more)

### Community 47 - "RegistryTests"
Cohesion: 0.20
Nodes (4): args(), fixture(), RegistryTests, invoke()

### Community 48 - "audit.py"
Cohesion: 0.29
Nodes (10): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+2 more)

### Community 50 - "pathlib"
Cohesion: 0.08
Nodes (6): ServiceScoreTests, WorkshopTests, compare(), expenses(), grade(), load()

### Community 51 - "manifest.json"
Cohesion: 0.15
Nodes (12): admission.txt, calls.json, financial_controller-trial.txt, financial_controller.txt, orders.json, pricing_analyst-trial.txt, pricing_analyst.txt, protocol.md (+4 more)

### Community 55 - "Модуль управления"
Cohesion: 0.12
Nodes (10): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления, FinanceScoreTests (+2 more)

### Community 58 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 59 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 62 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 63 - "finance"
Cohesion: 0.12
Nodes (17): finance, Безубыточность и запас прочности, Платёжный календарь и перенос остатков, Базовая смета и прогноз до завершения, Простой и дисконтированный срок окупаемости, Чистая приведённая стоимость проекта, Финансовая модель по факторам объёма и цены, План и факт при разном объёме работ (+9 more)

### Community 64 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 66 - "team_catalog"
Cohesion: 0.36
Nodes (7): git(), read_profile(), team_catalog(), local(), read(), register(), from_folder()

### Community 69 - "page"
Cohesion: 0.22
Nodes (7): page(), proposal(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 71 - "README.md"
Cohesion: 0.10
Nodes (18): Правила сравнения до получения ответов, Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники, Испытания и затраты, Как запустить (+10 more)

### Community 73 - "brief"
Cohesion: 0.09
Nodes (24): Как назначить финансовое задание, Как принять расчёт, От вопроса к заданию, Пример подбора для расчёта цены, Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA (+16 more)

### Community 74 - "connections.py"
Cohesion: 0.28
Nodes (13): builtin(), credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers() (+5 more)

### Community 75 - "Разработка JEBIGA"
Cohesion: 0.17
Nodes (12): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик (+4 more)

### Community 76 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 77 - "Как проверить утверждение"
Cohesion: 0.17
Nodes (12): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 1. Определите, что проверить, 2. Запросите подбор (+4 more)

### Community 78 - "main"
Cohesion: 0.19
Nodes (11): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), legacy_context(), main(), open_task(), project_language() (+3 more)

### Community 79 - "domain"
Cohesion: 0.26
Nodes (6): report(), source(), TestFactChecks, domain(), draft(), cli()

### Community 80 - "amount"
Cohesion: 0.25
Nodes (9): amount(), display(), describe_choice(), discover(), objective(), aggregate(), charge(), economy() (+1 more)

### Community 82 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 83 - "continuity/README.md"
Cohesion: 0.39
Nodes (4): Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа

### Community 84 - "runtime.py"
Cohesion: 0.19
Nodes (17): Как добавить методологию, Как получить инструкцию, blocked(), describe(), discover(), dispatch(), effort(), manage() (+9 more)

### Community 85 - "describe"
Cohesion: 0.20
Nodes (14): describe(), audit, coordination, engineering, execution, marketing, methodology, planning (+6 more)

### Community 86 - "test_facts.py"
Cohesion: 0.28
Nodes (7): admit(), claim(), fact(), finding(), review(), TestFactLibrary, TestFacts

### Community 87 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 88 - "0030-model-selection.md"
Cohesion: 0.15
Nodes (10): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение, ADR-0030. Выбор моделей по плану работ и учёт расходов, Границы решения, Материалы, Причина (+2 more)

### Community 89 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 90 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 92 - "Как подготовить подбор"
Cohesion: 0.13
Nodes (15): 1. Менеджер определяет работы, 2. Кадровая служба находит доступные модели, 4. Служба получает разрешение и сравнивает варианты, 5. Служба объясняет выбор и оформляет назначения, 6. Ведущий сверяет расходы, Где посмотреть обоснование и расходы, Как кадровая служба выбирает модели для команды, Как подготовить подбор (+7 more)

### Community 93 - "model_catalog.py"
Cohesion: 0.35
Nodes (8): account(), direct(), number(), price(), public(), read(), results(), router()

### Community 94 - "adapter_catalog.py"
Cohesion: 0.27
Nodes (9): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands() (+1 more)

### Community 95 - "Как подключить свой модуль правил"
Cohesion: 0.22
Nodes (9): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить актуальность записи, Как проверить результат до записи, Проверка в отдельном проекте (+1 more)

### Community 96 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 97 - "Справочник подключений JEBIGA"
Cohesion: 0.25
Nodes (8): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Режим рассуждений, Справочник подключений JEBIGA, Счётчики токенов

### Community 98 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 99 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 100 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 101 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 102 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 103 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 105 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 106 - "Кадровая служба команды"
Cohesion: 0.20
Nodes (10): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Какие модели доступны, Назначение сотрудника (+2 more)

### Community 107 - "Реестр моделей и тарифов"
Cohesion: 0.29
Nodes (7): Как читать результат, Обновление и отключение, Одно подключение через OpenRouter, Первый запуск, Подбор команды и стоимость, Прямые подключения, Реестр моделей и тарифов

### Community 108 - "Как включить сверку"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 109 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 110 - "Журнал изменений JEBIGA"
Cohesion: 0.29
Nodes (7): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, 2026-12-25, До переименования, Журнал изменений JEBIGA

### Community 111 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 112 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 113 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.40
Nodes (5): Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика

### Community 114 - "Все 75 сценариев"
Cohesion: 0.29
Nodes (7): Все 75 сценариев, Вход на выставку перенесли. Можно печатать билеты?, Выставка, Планетарий, Пункт выдачи, Что будет в других проектах, Что показали три учебных проекта

### Community 115 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 116 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 117 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 118 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 119 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), concise()

### Community 120 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 121 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 122 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 123 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 124 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 125 - "Источники методик JEBIGA"
Cohesion: 0.33
Nodes (6): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление, Финансы

### Community 126 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 129 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 130 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 131 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 132 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 133 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 134 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 135 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 136 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 137 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 138 - "Как финансовая команда проверяет решение"
Cohesion: 0.40
Nodes (5): Как проверить повторяемость, Как проходит проверка, Как финансовая команда проверяет решение, Кто входит в команду, Справочник методик

### Community 141 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 142 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 143 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 144 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 145 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 146 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 147 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 148 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 149 - "scope"
Cohesion: 0.22
Nodes (10): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, scope(), ADR-0024. Полномочия и приёмка работ, Последствия (+2 more)

### Community 150 - "ADR-0029. Обязательные методики профиля и проверка финансовых решений"
Cohesion: 0.50
Nodes (4): ADR-0029. Обязательные методики профиля и проверка финансовых решений, Последствия, Причина, Решение

### Community 152 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 153 - "audit/README.md"
Cohesion: 0.50
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 155 - "ADR-0022. Методики кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0022. Методики кадровой службы, Границы, Причина, Решение

### Community 157 - "ADR-0031. Управление вычислительными ресурсами и жизненным циклом моделей"
Cohesion: 0.50
Nodes (4): ADR-0031. Управление вычислительными ресурсами и жизненным циклом моделей, Последствия, Причина, Решение

### Community 158 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **57 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+52 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 761 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `brief` to `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `TestWorkspace`, `context`, `Управление проектом`, `Закупки и поддержка клиентов в сравнении с Codex`, `finance_score.py`, `Кадровая служба команды`, `Разработка JEBIGA`, `decision`, `Как проверить утверждение`, `Журнал изменений JEBIGA`, `workspace.py`, `run`, `monitor.py`, `Что меняют инструкции специалиста JEBIGA`, `digest`, `Как подключить свой модуль правил`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _57 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.1349527665317139 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `method` to `text`, `fact_checking`, `qualification.py`, `management_methods`, `teams.py`, `governance.py`, `digest`, `finance`, `effectiveness.py`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Should `re` be split into smaller, more focused modules?**
  _Cohesion score 0.05106382978723404 - nodes in this community are weakly interconnected._
- **Why does `digest()` connect `digest` to `text`, `Registry`, `json`, `__init__.py`, `proof`, `qualification.py`, `metering.py`, `audit.py`, `amount`, `governance.py`, `run`, `Ledger`, `manage_staff`, `effectiveness.py`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._