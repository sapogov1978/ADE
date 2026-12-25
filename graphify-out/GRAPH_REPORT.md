# Graph Report - JEBIGA  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2578 nodes · 7365 edges · 168 communities (137 shown, 31 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 378 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- knowledge.py
- Roster
- jebiga.py
- question
- relative
- qualification.py
- project_score.py
- Registry
- text
- decision
- TestReleases
- _api.py
- json
- governance.py
- Effectiveness
- re
- pathlib
- amount
- EmployeeTests
- effectiveness.py
- interview.py
- TestJEBIGA
- TestRuntime
- metering.py
- resources.py
- method_sources.py
- profiles
- experience.py
- runtime.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ManagementTests
- TestQualification
- RegistryTests
- connections.py
- TestSelection
- TestWorkspace
- Как подготовить подбор
- finance_score.py
- model_catalog.py
- runtime.md
- Что меняют инструкции специалиста JEBIGA
- proof
- Независимая проверка расчётов
- checked
- management_methods
- model_knowledge.py
- agent_brief
- __init__.py
- TestSelection
- sys
- service_score.py
- manifest.json
- role_comparison.py
- AdapterTests
- README.md
- TestPublications
- adapter_catalog.py
- PackageTests
- interview_benchmark.py
- Память проекта, зависимости и сообщения
- ProviderTests
- StaffMethods
- ollama.py
- workspace.py
- KnowledgeTests
- FinanceTests
- ServiceReviewTests
- interface
- vault.py
- TestBuildRelease
- method
- JEBIGA Core 0.26.0
- Источники методик JEBIGA
- publications.py
- test_verification.py
- teams.py
- datetime
- Кадровая служба команды
- digest
- Работа с JEBIGA
- Модуль управления
- editions.py
- .staff
- finance
- commands
- page
- Как работает JEBIGA
- TestBudget
- counts
- monitor.py
- Разработка JEBIGA
- Методологии
- tomllib
- Как проверить опыт
- match
- Как включить сверку
- Сотрудники проекта и назначения в команду
- problem
- blocked
- platform
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- continuity/README.md
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- ChatTests
- test_facts.py
- portfolio.py
- Реестр моделей и тарифов
- Как собрать команду под задачу
- audit.py
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Все 75 сценариев
- Как команда управляет проектом
- JEBIGA-NNN
- Как подключить модель сотруднику
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- ADR-0030. Выбор моделей по плану работ и учёт расходов
- gemini.py
- team_catalog
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- Как финансовая команда проверяет решение
- describe
- workshop/README.md
- fact_checking
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- Бюджет проекта
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- ADR-0028. Совместная оценка участия исполнителя
- ADR-0029. Обязательные методики профиля и проверка финансовых решений
- plan/README.md
- Как проверить утверждение
- chat-start.md
- install.py
- TestAudit
- Работа с репозиторием JEBIGA
- Журнал изменений JEBIGA
- Свои агенты и компетенции
- ProportionalTests
- Независимый аудит проекта
- Что известно о моделях
- language_tag
- language_prompt.py
- Как запустить JEBIGA в своём чате
- Как JEBIGA проверяет факты
- TestComposition
- Когда подключать модель к JEBIGA
- Протокол сравнения на проектах с изменениями

## God Nodes (most connected - your core abstractions)
1. `checked()` - 116 edges
2. `digest()` - 89 edges
3. `text()` - 86 edges
4. `method()` - 73 edges
5. `TestReleases` - 63 edges
6. `profiles()` - 53 edges
7. `proof()` - 48 edges
8. `amount()` - 39 edges
9. `check_path()` - 37 edges
10. `manage_staff()` - 37 edges

## Surprising Connections (you probably didn't know these)
- `Проверьте утверждение` --references--> `pending()`  [INFERRED]
  components/interview/methods/interview/fact_checking.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Как проверить результаты` --references--> `criteria()`  [INFERRED]
  docs/comparison/README.md → .agents/skills/jebiga/scripts/policy/effectiveness.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/jebiga/scripts/jebiga.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/experience.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/staffing.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (168 total, 31 thin omitted)

### Community 0 - "knowledge.py"
Cohesion: 0.22
Nodes (23): Заявка и решение, append(), history(), accept(), brief(), catalog(), exam(), examine() (+15 more)

### Community 1 - "Roster"
Cohesion: 0.13
Nodes (8): install(), prepare(), proposal(), run(), now(), permission(), Roster, same_method()

### Community 2 - "jebiga.py"
Cohesion: 0.18
Nodes (29): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), git(), include_extensions() (+21 more)

### Community 3 - "question"
Cohesion: 0.06
Nodes (44): 4. Передайте результаты исследования, Выбор подхода, Как выбрать кадровую методику, conflict(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям (+36 more)

### Community 4 - "relative"
Cohesion: 0.13
Nodes (15): validate(), build(), assign(), include(), listing(), run(), source(), read() (+7 more)

### Community 5 - "qualification.py"
Cohesion: 0.18
Nodes (14): guide(), bind(), check(), exact(), get(), grant(), link(), run() (+6 more)

### Community 6 - "project_score.py"
Cohesion: 0.05
Nodes (32): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+24 more)

### Community 7 - "Registry"
Cohesion: 0.10
Nodes (4): Registry, failures(), Requirements, visit()

### Community 8 - "text"
Cohesion: 0.13
Nodes (33): experiment(), check_conditions(), current_files(), day(), gate(), guard(), open_claim(), participant() (+25 more)

### Community 9 - "decision"
Cohesion: 0.21
Nodes (6): 3. Выберите исполнителя, Как привязать разрешение к допуску, Как снять задание с плана, decision(), TestService, next_version()

### Community 10 - "TestReleases"
Cohesion: 0.13
Nodes (3): run(), TestReleases, commands()

### Community 11 - "_api.py"
Cohesion: 0.22
Nodes (7): chat_answer(), chat_request(), exchange(), serve(), build(), handle(), build()

### Community 12 - "json"
Cohesion: 0.11
Nodes (3): method_report(), reviewed(), TestAuditRules

### Community 13 - "governance.py"
Cohesion: 0.17
Nodes (27): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+19 more)

### Community 14 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 15 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 17 - "amount"
Cohesion: 0.19
Nodes (5): amount(), forecast(), Ledger, quantities(), manage_budget()

### Community 19 - "effectiveness.py"
Cohesion: 0.19
Nodes (16): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+8 more)

### Community 20 - "interview.py"
Cohesion: 0.05
Nodes (75): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), active(), attachments(), changed_files() (+67 more)

### Community 22 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 23 - "metering.py"
Cohesion: 0.21
Nodes (18): aggregate(), charge(), economy(), fields(), history(), load(), measured(), normalize() (+10 more)

### Community 24 - "resources.py"
Cohesion: 0.20
Nodes (19): auto(), clock(), codex_models(), configs(), credentials(), deadline(), diff(), expired() (+11 more)

### Community 25 - "method_sources.py"
Cohesion: 0.13
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 26 - "profiles"
Cohesion: 0.05
Nodes (40): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+32 more)

### Community 27 - "experience.py"
Cohesion: 0.23
Nodes (8): collect(), identity(), inform(), observed(), report(), reviews(), roots(), samples()

### Community 28 - "runtime.py"
Cohesion: 0.16
Nodes (13): Как добавить методологию, 3. Служба закрепляет тарифы и контрольные случаи, Как получить инструкцию, describe(), dispatch(), effort(), invoke(), output() (+5 more)

### Community 29 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 31 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 32 - "RegistryTests"
Cohesion: 0.16
Nodes (5): args(), fixture(), RegistryTests, reply(), invoke()

### Community 33 - "connections.py"
Cohesion: 0.25
Nodes (17): builtin(), credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers() (+9 more)

### Community 36 - "Как подготовить подбор"
Cohesion: 0.22
Nodes (9): 1. Менеджер определяет работы, 2. Кадровая служба находит доступные модели, 4. Служба получает разрешение и сравнивает варианты, 5. Служба объясняет выбор и оформляет назначения, 6. Ведущий сверяет расходы, Где посмотреть обоснование и расходы, Как кадровая служба выбирает модели для команды, Как подготовить подбор (+1 more)

### Community 37 - "finance_score.py"
Cohesion: 0.14
Nodes (20): Как проверить расчёты, Как проходило испытание, Помогает ли постоянная финансовая команда точнее считать цены?, Почему в заказе P28 выбрали 1554 при лимите 1555, Проверка по заказам, Расход токенов и время вызовов, Сколько заказов рассчитали верно, batches() (+12 more)

### Community 38 - "model_catalog.py"
Cohesion: 0.21
Nodes (12): account(), claude_capabilities(), direct(), finance(), number(), percent(), price(), public() (+4 more)

### Community 39 - "runtime.md"
Cohesion: 0.16
Nodes (10): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение, ADR-0031. Управление вычислительными ресурсами и жизненным циклом моделей, Открытые данные и опыт организации, Последствия (+2 more)

### Community 40 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 41 - "proof"
Cohesion: 0.18
Nodes (18): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+10 more)

### Community 42 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 43 - "checked"
Cohesion: 0.22
Nodes (21): active_methods(), add_roles(), assign(), assignment_lock(), execute(), legacy_context(), load_policy(), local_profiles() (+13 more)

### Community 44 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 45 - "model_knowledge.py"
Cohesion: 0.16
Nodes (9): commands(), entry(), index(), public(), read(), sources(), update(), commands() (+1 more)

### Community 46 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 47 - "__init__.py"
Cohesion: 0.08
Nodes (41): api(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Directory, before_brief() (+33 more)

### Community 49 - "sys"
Cohesion: 0.13
Nodes (6): handle(), handle(), settings(), add_catalog(), build(), snapshot()

### Community 50 - "service_score.py"
Cohesion: 0.11
Nodes (5): WorkshopTests, compare(), expenses(), grade(), load()

### Community 51 - "manifest.json"
Cohesion: 0.15
Nodes (12): admission.txt, calls.json, financial_controller-trial.txt, financial_controller.txt, orders.json, pricing_analyst-trial.txt, pricing_analyst.txt, protocol.md (+4 more)

### Community 52 - "role_comparison.py"
Cohesion: 0.27
Nodes (7): briefs(), digest(), main(), observe(), prompt(), report(), seconds()

### Community 54 - "README.md"
Cohesion: 0.09
Nodes (19): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Правила сравнения до получения ответов, Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего, Испытания и затраты (+11 more)

### Community 56 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 58 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 60 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 64 - "workspace.py"
Cohesion: 0.09
Nodes (39): Выбор команды, Выполнение, Работа с задачей в чате, alert(), dependencies(), received(), analyse(), Basis (+31 more)

### Community 67 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 68 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 69 - "vault.py"
Cohesion: 0.48
Nodes (3): backend(), prompt(), read()

### Community 71 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 72 - "JEBIGA Core 0.26.0"
Cohesion: 0.15
Nodes (13): JEBIGA Core 0.26.0, Выпуски ролей, Модуль управления, Подключение готовой команды, Предыдущие установки, Продолжение задачи, Сборка команды в проекте, Свои агенты и экспертизы (+5 more)

### Community 73 - "Источники методик JEBIGA"
Cohesion: 0.33
Nodes (6): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление, Финансы

### Community 74 - "publications.py"
Cohesion: 0.25
Nodes (17): display(), block_html(), budget_html(), cards(), cashflow_html(), chapter_html(), e(), percentage() (+9 more)

### Community 76 - "teams.py"
Cohesion: 0.21
Nodes (12): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_chat(), build_components(), build_core() (+4 more)

### Community 77 - "datetime"
Cohesion: 0.12
Nodes (3): ServiceScoreTests, main(), render()

### Community 79 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (19): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+11 more)

### Community 80 - "digest"
Cohesion: 0.23
Nodes (13): benchmark(), discover(), evidence(), explain(), fingerprint(), instructions(), score(), validate_evidence() (+5 more)

### Community 81 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 83 - "Модуль управления"
Cohesion: 0.12
Nodes (11): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как менеджер и кадровая служба оценивают участие, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления (+3 more)

### Community 84 - "editions.py"
Cohesion: 0.18
Nodes (12): apply(), check(), encode(), fields(), propose(), render(), resolve(), revise() (+4 more)

### Community 86 - "finance"
Cohesion: 0.12
Nodes (17): finance, Безубыточность и запас прочности, Платёжный календарь и перенос остатков, Базовая смета и прогноз до завершения, Простой и дисконтированный срок окупаемости, Чистая приведённая стоимость проекта, Финансовая модель по факторам объёма и цены, План и факт при разном объёме работ (+9 more)

### Community 87 - "commands"
Cohesion: 0.16
Nodes (16): commands(), commands(), commands(), commands(), commands(), commands(), commands(), result_options() (+8 more)

### Community 88 - "page"
Cohesion: 0.22
Nodes (7): page(), proposal(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 89 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 91 - "counts"
Cohesion: 0.23
Nodes (4): counts(), detail(), parse(), parse()

### Community 92 - "monitor.py"
Cohesion: 0.12
Nodes (6): changes(), Document, download(), excerpt(), public(), Redirect

### Community 93 - "Разработка JEBIGA"
Cohesion: 0.17
Nodes (12): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик (+4 more)

### Community 94 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 95 - "tomllib"
Cohesion: 0.24
Nodes (3): main(), packages(), render()

### Community 96 - "Как проверить опыт"
Cohesion: 0.40
Nodes (5): Как проверить опыт, Как провести новый опыт с Codex, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз

### Community 97 - "match"
Cohesion: 0.15
Nodes (7): describe_choice(), objective(), alternative(), combinations(), search(), concise(), match()

### Community 98 - "Как включить сверку"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 99 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 100 - "problem"
Cohesion: 0.25
Nodes (9): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+1 more)

### Community 101 - "blocked"
Cohesion: 0.11
Nodes (20): Как назначить финансовое задание, Как принять расчёт, От вопроса к заданию, Пример подбора для расчёта цены, 1. Опишите задание, 2. Проведите проверку, 4. Проверьте изменения, Испытание и допуск (+12 more)

### Community 102 - "platform"
Cohesion: 0.25
Nodes (7): platform(), ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 103 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 104 - "continuity/README.md"
Cohesion: 0.16
Nodes (12): Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа, Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением (+4 more)

### Community 105 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 106 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 107 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 108 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 110 - "test_facts.py"
Cohesion: 0.28
Nodes (7): admit(), claim(), fact(), finding(), review(), TestFactLibrary, TestFacts

### Community 111 - "portfolio.py"
Cohesion: 0.15
Nodes (16): Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Расчёты и поручения, Сборка, Согласование, Управление проектом (+8 more)

### Community 112 - "Реестр моделей и тарифов"
Cohesion: 0.29
Nodes (7): Как читать результат, Обновление и отключение, Одно подключение через OpenRouter, Первый запуск, Подбор команды и стоимость, Прямые подключения, Реестр моделей и тарифов

### Community 113 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 114 - "audit.py"
Cohesion: 0.27
Nodes (11): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+3 more)

### Community 115 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 116 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 117 - "Все 75 сценариев"
Cohesion: 0.29
Nodes (7): Все 75 сценариев, Вход на выставку перенесли. Можно печатать билеты?, Выставка, Планетарий, Пункт выдачи, Что будет в других проектах, Что показали три учебных проекта

### Community 118 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 119 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 120 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 121 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 122 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 123 - "ADR-0030. Выбор моделей по плану работ и учёт расходов"
Cohesion: 0.33
Nodes (6): ADR-0030. Выбор моделей по плану работ и учёт расходов, Границы решения, Материалы, Причина, Решение, Учёт расходов

### Community 125 - "team_catalog"
Cohesion: 0.18
Nodes (10): team_catalog(), local(), read(), register(), from_archive(), read(), from_folder(), load() (+2 more)

### Community 126 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 127 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 128 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 129 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 130 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 131 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 132 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 133 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 134 - "Как финансовая команда проверяет решение"
Cohesion: 0.40
Nodes (5): Как проверить повторяемость, Как проходит проверка, Как финансовая команда проверяет решение, Кто входит в команду, Справочник методик

### Community 135 - "describe"
Cohesion: 0.20
Nodes (14): describe(), audit, coordination, engineering, execution, marketing, methodology, planning (+6 more)

### Community 136 - "workshop/README.md"
Cohesion: 0.33
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 137 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 138 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 139 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 140 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 141 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.21
Nodes (8): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение, ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 142 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 143 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 144 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 145 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 146 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 147 - "ADR-0028. Совместная оценка участия исполнителя"
Cohesion: 0.50
Nodes (4): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение

### Community 148 - "ADR-0029. Обязательные методики профиля и проверка финансовых решений"
Cohesion: 0.50
Nodes (4): ADR-0029. Обязательные методики профиля и проверка финансовых решений, Последствия, Причина, Решение

### Community 149 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 150 - "Как проверить утверждение"
Cohesion: 0.25
Nodes (8): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 3. Получите заключение, ref()

### Community 153 - "install.py"
Cohesion: 0.36
Nodes (4): claude_entry(), install(), module_payload(), payload()

### Community 155 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 156 - "Журнал изменений JEBIGA"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, 2026-12-25, Журнал изменений JEBIGA

### Community 157 - "Свои агенты и компетенции"
Cohesion: 0.33
Nodes (6): Где искать готовые решения, Как добавить методику, Как назначить экспертизу, Как определить и проверить компетенцию, Как создать агента, Свои агенты и компетенции

### Community 159 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 160 - "Что известно о моделях"
Cohesion: 0.40
Nodes (5): Как объединить проекты, Как читать опыт организации, Обновление, Открытые сведения, Что известно о моделях

### Community 163 - "Как запустить JEBIGA в своём чате"
Cohesion: 0.40
Nodes (5): Если чат открывает локальный проект, Если чат принимает ZIP и выполняет Python, Если чат принимает только текст, Как запустить JEBIGA в своём чате, Когда нужен отдельный ключ

### Community 164 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 166 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

### Community 167 - "Протокол сравнения на проектах с изменениями"
Cohesion: 0.50
Nodes (4): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом

## Knowledge Gaps
- **57 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+52 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 782 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `knowledge.py`, `Roster`, `jebiga.py`, `question`, `relative`, `qualification.py`, `text`, `governance.py`, `re`, `amount`, `effectiveness.py`, `metering.py`, `resources.py`, `experience.py`, `runtime.py`, `connections.py`, `proof`, `model_knowledge.py`, `agent_brief`, `__init__.py`, `adapter_catalog.py`, `workspace.py`, `publications.py`, `teams.py`, `editions.py`, `monitor.py`, `match`, `problem`, `blocked`, `portfolio.py`, `audit.py`, `team_catalog`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _57 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Roster` be split into smaller, more focused modules?**
  _Cohesion score 0.12807881773399016 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `method` to `relative`, `qualification.py`, `text`, `fact_checking`, `management_methods`, `governance.py`, `effectiveness.py`, `editions.py`, `finance`, `runtime.py`, `tomllib`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.060678962844159315 - nodes in this community are weakly interconnected._
- **Why does `Пакеты методик` connect `interview.py` to `references/staffing.md`, `runtime.py`, `re`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._