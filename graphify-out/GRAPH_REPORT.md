# Graph Report - JEBIGA  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2621 nodes · 7492 edges · 163 communities (126 shown, 37 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 396 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- checked
- .run_cli
- interview.py
- metering.py
- knowledge.py
- plan.py
- question
- Ledger
- text
- __init__.py
- Registry
- decision
- project_trial.py
- json
- _api.py
- governance.py
- Effectiveness
- re
- business_benchmarks.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- teams.py
- manage_staff
- resources.py
- digest
- collections
- ManagementTests
- TestQualification
- RegistryTests
- connections.py
- role_comparison.py
- TestWorkspace
- runtime.py
- TestSelection
- finance_score.py
- TransportTests
- model_catalog.py
- commands
- TestBudget
- audit.py
- model_knowledge.py
- TestSelection
- manifest.json
- AdapterTests
- TestPublications
- adapter_catalog.py
- profiles
- interview_benchmark.py
- FinanceScoreTests
- ProviderTests
- StaffMethods
- KnowledgeTests
- build_release.py
- ChatTests
- FinanceTests
- ServiceReviewTests
- interface
- vault.py
- TestBuildRelease
- proof
- TestFigures
- update_model_knowledge.py
- README.md
- WorkshopTests
- context
- monitor.py
- editions.py
- .test_interview_staffing_and_expert_review_on_installed_team
- Работа с JEBIGA
- experience.py
- tomllib
- amount
- os
- portfolio.py
- Как работает JEBIGA
- Кадровая служба команды
- management_methods
- workspace.py
- Разработка JEBIGA
- Методологии
- Модуль управления
- agent_brief
- Как подготовить подбор
- method
- memory
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как подключить свой модуль правил
- TestReleases
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- revision
- finance
- Сотрудники проекта и назначения в команду
- Справочник подключений JEBIGA
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Что получилось на каждом этапе
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- TestAudit
- Реестр моделей и тарифов
- Работа с репозиторием JEBIGA
- Журнал изменений JEBIGA
- Как собрать команду под задачу
- ADR-0005. Границы Core, общая память и обмен данными
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Все 75 сценариев
- Как команда управляет проектом
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- ADR-0001. Независимость JEBIGA Core от состава команды
- describe
- ADR-0030. Выбор моделей по плану работ и учёт расходов
- Источники методик JEBIGA
- main
- ProportionalTests
- fact_checking
- runtime.md
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- Project
- ADR-0026. Когда можно использовать прежние оценки
- install.py
- Как проверить опыт
- Как JEBIGA проверяет факты
- Как финансовая команда проверяет решение
- TestComposition
- Как назначить финансовое задание
- team_catalog
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- language_prompt.py
- ADR-0029. Обязательные методики профиля и проверка финансовых решений
- Протокол сравнения на проектах с изменениями
- .test_recruitment_does_not_replace_admission_or_restore_it_after_release
- Выполнение
- Team
- Как проходит интервью
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- Как испытать независимого аудитора
- chat-start.md
- TestPricing
- ServiceScoreTests
- manifest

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
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/jebiga/scripts/jebiga.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `2. Зарегистрируйте утверждение` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/facts.md → tests/test_knowledge.py
- `Подключение модели` --references--> `demo()`  [INFERRED]
  .agents/skills/jebiga/references/adapters.md → tools/project_score.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/experience.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/staffing.py -> .agents/skills/jebiga/scripts/policy/workplan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/comparison.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/metering.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (163 total, 37 thin omitted)

### Community 0 - "checked"
Cohesion: 0.15
Nodes (40): active_methods(), add_roles(), assign(), catalog(), check_conflicts(), current_catalog(), describe(), extend_task() (+32 more)

### Community 2 - "interview.py"
Cohesion: 0.06
Nodes (66): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), Запись, active(), attachments() (+58 more)

### Community 3 - "metering.py"
Cohesion: 0.13
Nodes (28): evidence(), explain(), fingerprint(), score(), validate_evidence(), aggregate(), charge(), economy() (+20 more)

### Community 4 - "knowledge.py"
Cohesion: 0.22
Nodes (23): Заявка и решение, append(), history(), accept(), brief(), exam(), examine(), pending() (+15 more)

### Community 5 - "plan.py"
Cohesion: 0.28
Nodes (14): assemble(), chapter(), current(), encode(), graph(), ids(), items(), outline() (+6 more)

### Community 6 - "question"
Cohesion: 0.06
Nodes (47): 4. Передайте результаты исследования, Выбор подхода, Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу (+39 more)

### Community 7 - "Ledger"
Cohesion: 0.13
Nodes (10): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+2 more)

### Community 8 - "text"
Cohesion: 0.11
Nodes (30): experiment(), check_conditions(), current_files(), day(), guard(), open_claim(), participant(), review() (+22 more)

### Community 9 - "__init__.py"
Cohesion: 0.13
Nodes (26): load(), install(), prepare(), proposal(), run(), before_brief(), before_result(), check_team_methods() (+18 more)

### Community 11 - "Registry"
Cohesion: 0.10
Nodes (6): gate(), require_refs(), Registry, failures(), Requirements, basis()

### Community 12 - "decision"
Cohesion: 0.06
Nodes (30): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+22 more)

### Community 13 - "project_trial.py"
Cohesion: 0.09
Nodes (21): Зачем нужна контрольная программа, aggregate(), demo(), demo_week(), diff(), evaluate(), markdown(), material_names() (+13 more)

### Community 14 - "json"
Cohesion: 0.08
Nodes (6): handle(), handle(), settings(), method_report(), reviewed(), TestAuditRules

### Community 15 - "_api.py"
Cohesion: 0.10
Nodes (12): chat_answer(), chat_request(), counts(), detail(), exchange(), serve(), parse(), build() (+4 more)

### Community 16 - "governance.py"
Cohesion: 0.14
Nodes (30): gate(), admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive() (+22 more)

### Community 17 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 18 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 19 - "business_benchmarks.py"
Cohesion: 0.15
Nodes (22): Испытания по направлениям, Как объединить проекты, Как читать опыт организации, Как читать результаты, Обновление, Открытые сведения, Что известно о моделях, aipm() (+14 more)

### Community 22 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 23 - "teams.py"
Cohesion: 0.12
Nodes (23): validate(), build(), assign(), include(), listing(), run(), source(), read() (+15 more)

### Community 24 - "manage_staff"
Cohesion: 0.12
Nodes (12): api(), Directory, latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), alert() (+4 more)

### Community 25 - "resources.py"
Cohesion: 0.21
Nodes (18): auto(), clock(), codex_models(), credentials(), deadline(), diff(), expired(), identity() (+10 more)

### Community 26 - "digest"
Cohesion: 0.22
Nodes (17): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+9 more)

### Community 27 - "collections"
Cohesion: 0.18
Nodes (4): compare(), expenses(), grade(), load()

### Community 29 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 30 - "RegistryTests"
Cohesion: 0.16
Nodes (5): args(), fixture(), RegistryTests, reply(), invoke()

### Community 31 - "connections.py"
Cohesion: 0.22
Nodes (16): discover(), entry(), builtin(), credential_state(), discover(), environment(), get_key(), local_models() (+8 more)

### Community 32 - "role_comparison.py"
Cohesion: 0.27
Nodes (7): briefs(), digest(), main(), observe(), prompt(), report(), seconds()

### Community 33 - "TestWorkspace"
Cohesion: 0.21
Nodes (8): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, TestWorkspace, send()

### Community 34 - "runtime.py"
Cohesion: 0.23
Nodes (15): benchmark(), discover(), blocked(), describe(), dispatch(), effort(), manage(), now() (+7 more)

### Community 36 - "finance_score.py"
Cohesion: 0.14
Nodes (20): Как проверить расчёты, Как проходило испытание, Помогает ли постоянная финансовая команда точнее считать цены?, Почему в заказе P28 выбрали 1554 при лимите 1555, Проверка по заказам, Расход токенов и время вызовов, Сколько заказов рассчитали верно, batches() (+12 more)

### Community 38 - "model_catalog.py"
Cohesion: 0.21
Nodes (12): account(), claude_capabilities(), direct(), finance(), number(), percent(), price(), public() (+4 more)

### Community 39 - "commands"
Cohesion: 0.16
Nodes (16): commands(), commands(), commands(), commands(), commands(), commands(), commands(), result_options() (+8 more)

### Community 41 - "audit.py"
Cohesion: 0.28
Nodes (9): check_report(), current(), decide(), finish(), materials(), prepare(), reviews(), run() (+1 more)

### Community 42 - "model_knowledge.py"
Cohesion: 0.19
Nodes (7): entry(), index(), public(), read(), sources(), update(), references()

### Community 44 - "manifest.json"
Cohesion: 0.15
Nodes (12): admission.txt, calls.json, financial_controller-trial.txt, financial_controller.txt, orders.json, pricing_analyst-trial.txt, pricing_analyst.txt, protocol.md (+4 more)

### Community 47 - "adapter_catalog.py"
Cohesion: 0.27
Nodes (8): commands(), load(), manage(), metadata(), path_for(), commands(), commands(), commands()

### Community 48 - "profiles"
Cohesion: 0.05
Nodes (40): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+32 more)

### Community 49 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 50 - "FinanceScoreTests"
Cohesion: 0.20
Nodes (4): Как выбрать объём проверки, FinanceScoreTests, independent(), part()

### Community 55 - "build_release.py"
Cohesion: 0.24
Nodes (12): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_chat(), build_components(), build_core() (+4 more)

### Community 58 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 59 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 60 - "vault.py"
Cohesion: 0.48
Nodes (3): backend(), prompt(), read()

### Community 62 - "proof"
Cohesion: 0.21
Nodes (16): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+8 more)

### Community 65 - "README.md"
Cohesion: 0.06
Nodes (32): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат, ADR-0028. Совместная оценка участия исполнителя, Где применять (+24 more)

### Community 69 - "context"
Cohesion: 0.08
Nodes (31): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+23 more)

### Community 70 - "monitor.py"
Cohesion: 0.13
Nodes (5): Document, download(), public(), Redirect, check()

### Community 71 - "editions.py"
Cohesion: 0.18
Nodes (11): apply(), check(), encode(), fields(), guide(), propose(), render(), resolve() (+3 more)

### Community 72 - ".test_interview_staffing_and_expert_review_on_installed_team"
Cohesion: 0.18
Nodes (12): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+4 more)

### Community 73 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 74 - "experience.py"
Cohesion: 0.13
Nodes (12): collect(), identity(), inform(), observed(), report(), reviews(), roots(), samples() (+4 more)

### Community 75 - "tomllib"
Cohesion: 0.08
Nodes (23): encode(), main(), Document, fetch(), fingerprint(), main(), NoRedirect, refresh() (+15 more)

### Community 76 - "amount"
Cohesion: 0.16
Nodes (23): amount(), display(), quantities(), describe_choice(), instructions(), objective(), block_html(), budget_html() (+15 more)

### Community 77 - "os"
Cohesion: 0.25
Nodes (4): invoke(), add_catalog(), build(), snapshot()

### Community 78 - "portfolio.py"
Cohesion: 0.12
Nodes (18): Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Расчёты и поручения, Сборка, Согласование, Управление проектом (+10 more)

### Community 79 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 80 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 82 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 83 - "workspace.py"
Cohesion: 0.33
Nodes (9): commands(), identifier(), latest_notice(), message(), notice_key(), notify(), now(), positive() (+1 more)

### Community 84 - "Разработка JEBIGA"
Cohesion: 0.07
Nodes (22): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, Как выбрать методику (+14 more)

### Community 85 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 86 - "Модуль управления"
Cohesion: 0.25
Nodes (8): Как вести задачу, Как измерить вклад участников, Как менеджер и кадровая служба оценивают участие, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления, delivery()

### Community 87 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 88 - "Как подготовить подбор"
Cohesion: 0.12
Nodes (15): Как добавить методологию, 1. Менеджер определяет работы, 2. Кадровая служба находит доступные модели, 3. Служба закрепляет тарифы и контрольные случаи, 4. Служба получает разрешение и сравнивает варианты, 5. Служба объясняет выбор и оформляет назначения, 6. Ведущий сверяет расходы, Где посмотреть обоснование и расходы (+7 more)

### Community 89 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 90 - "memory"
Cohesion: 0.28
Nodes (12): publish(), analyse(), Basis, database(), entry(), graph(), latest(), memory() (+4 more)

### Community 91 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 92 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как проверить актуальность записи, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+2 more)

### Community 94 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 95 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 96 - "revision"
Cohesion: 0.12
Nodes (19): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски (+11 more)

### Community 97 - "finance"
Cohesion: 0.12
Nodes (17): finance, Безубыточность и запас прочности, Платёжный календарь и перенос остатков, Базовая смета и прогноз до завершения, Простой и дисконтированный срок окупаемости, Чистая приведённая стоимость проекта, Финансовая модель по факторам объёма и цены, План и факт при разном объёме работ (+9 more)

### Community 98 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 99 - "Справочник подключений JEBIGA"
Cohesion: 0.25
Nodes (8): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Режим рассуждений, Справочник подключений JEBIGA, Счётчики токенов

### Community 100 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 101 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 102 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 103 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 104 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 105 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 107 - "Реестр моделей и тарифов"
Cohesion: 0.29
Nodes (7): Как читать результат, Обновление и отключение, Одно подключение через OpenRouter, Первый запуск, Подбор команды и стоимость, Прямые подключения, Реестр моделей и тарифов

### Community 108 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 109 - "Журнал изменений JEBIGA"
Cohesion: 0.29
Nodes (7): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, 2026-12-25, До переименования, Журнал изменений JEBIGA

### Community 110 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 111 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 112 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 113 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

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

### Community 119 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 120 - "describe"
Cohesion: 0.20
Nodes (14): describe(), audit, coordination, engineering, execution, marketing, methodology, planning (+6 more)

### Community 121 - "ADR-0030. Выбор моделей по плану работ и учёт расходов"
Cohesion: 0.16
Nodes (11): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение, ADR-0030. Выбор моделей по плану работ и учёт расходов, Границы решения, Материалы (+3 more)

### Community 122 - "Источники методик JEBIGA"
Cohesion: 0.33
Nodes (6): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление, Финансы

### Community 123 - "main"
Cohesion: 0.26
Nodes (9): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), project_language(), set_language(), show_context() (+1 more)

### Community 125 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 126 - "runtime.md"
Cohesion: 0.10
Nodes (19): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+11 more)

### Community 127 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 128 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 129 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 130 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 131 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 132 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 134 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 135 - "install.py"
Cohesion: 0.36
Nodes (4): claude_entry(), install(), module_payload(), payload()

### Community 136 - "Как проверить опыт"
Cohesion: 0.29
Nodes (6): Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз

### Community 137 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 138 - "Как финансовая команда проверяет решение"
Cohesion: 0.40
Nodes (5): Как проверить повторяемость, Как проходит проверка, Как финансовая команда проверяет решение, Кто входит в команду, Справочник методик

### Community 140 - "Как назначить финансовое задание"
Cohesion: 0.50
Nodes (4): Как назначить финансовое задание, Как принять расчёт, От вопроса к заданию, Пример подбора для расчёта цены

### Community 141 - "team_catalog"
Cohesion: 0.47
Nodes (5): git(), team_catalog(), local(), read(), register()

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

### Community 150 - "ADR-0029. Обязательные методики профиля и проверка финансовых решений"
Cohesion: 0.50
Nodes (4): ADR-0029. Обязательные методики профиля и проверка финансовых решений, Последствия, Причина, Решение

### Community 151 - "Протокол сравнения на проектах с изменениями"
Cohesion: 0.50
Nodes (4): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом

### Community 153 - "Выполнение"
Cohesion: 0.67
Nodes (3): Выбор команды, Выполнение, Работа с задачей в чате

### Community 155 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 156 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.40
Nodes (5): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ

### Community 157 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **57 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+52 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 796 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **37 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `metering.py`, `knowledge.py`, `plan.py`, `question`, `Ledger`, `text`, `__init__.py`, `team_catalog`, `governance.py`, `re`, `teams.py`, `manage_staff`, `resources.py`, `digest`, `connections.py`, `runtime.py`, `model_knowledge.py`, `adapter_catalog.py`, `proof`, `monitor.py`, `editions.py`, `experience.py`, `amount`, `portfolio.py`, `workspace.py`, `Модуль управления`, `agent_brief`, `Как подготовить подбор`, `memory`, `main`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _57 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `checked` be split into smaller, more focused modules?**
  _Cohesion score 0.14708603145235893 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `knowledge.py` to `revision`, `TestWorkspace`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `context`, `finance_score.py`, `editions.py`, `Как проверить опыт`, `Закупки и поддержка клиентов в сравнении с Codex`, `Работа с JEBIGA`, `decision`, `Как назначить финансовое задание`, `portfolio.py`, `Журнал изменений JEBIGA`, `Кадровая служба команды`, `Разработка JEBIGA`, `Протокол сравнения на проектах с изменениями`, `memory`, `runtime.md`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Should `.run_cli` be split into smaller, more focused modules?**
  _Cohesion score 0.1383399209486166 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `checked`, `management_methods`, `describe`, `agent_brief`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._