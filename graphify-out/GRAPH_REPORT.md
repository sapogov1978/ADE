# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2286 nodes · 6504 edges · 144 communities (113 shown, 31 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 345 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- knowledge.py
- interview.py
- checked
- TestReleases
- question
- manage_staff
- project_trial.py
- publications.py
- runtime.py
- Registry
- os
- digest
- re
- TestService
- relative
- json
- proof
- Effectiveness
- _api.py
- __init__.py
- plan.py
- effectiveness.py
- teams.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- governance.py
- ManagementTests
- TestQualification
- argparse
- TestWorkspace
- TestBudget
- test_facts.py
- profiles
- audit.py
- commands
- TestSelection
- service_score.py
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- StaffMethods
- workspace.py
- ChatTests
- FinanceTests
- ServiceReviewTests
- interface
- TestBuildRelease
- TransportTests
- TestAuditRules
- TestFigures
- method_sources.py
- Как собрать документы проекта
- Как подключить свой модуль правил
- Directory
- method
- README.md
- decision
- .staff
- qualification.py
- Работа с JEBIGA
- Кадровая служба команды
- extensions.md
- page
- Как работает JEBIGA
- context
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- management_methods
- agent_brief
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- Как команда обновляет методики
- text
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Что получилось на каждом этапе
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- fact_checks.py
- TestAudit
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Все 75 сценариев
- Как команда управляет проектом
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- read_profile
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- describe
- Источники методик JEBIGA
- Стоит ли проводить мастерскую на фестивале
- ProportionalTests
- Независимый аудит проекта
- Независимая проверка расчётов
- hashlib
- Team
- Журнал изменений JEBIGA
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- fact-checking.md
- Как финансовая команда проверяет решение
- TestComposition
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0029. Обязательные методики профиля и проверка финансовых решений
- Как проходит интервью
- Как испытать независимого аудитора
- chat-start.md
- counts
- fact_checking
- selection.py
- PackageTests
- Как включить сверку
- Document
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- grok.py
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- ADR-0023. Оценка решений кадровой службы
- ADR-0028. Совместная оценка участия исполнителя
- ServiceScoreTests
- WorkshopTests

## God Nodes (most connected - your core abstractions)
1. `checked()` - 105 edges
2. `text()` - 80 edges
3. `method()` - 73 edges
4. `digest()` - 71 edges
5. `TestReleases` - 61 edges
6. `profiles()` - 53 edges
7. `proof()` - 48 edges
8. `check_path()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Проверьте утверждение` --references--> `pending()`  [INFERRED]
  components/interview/methods/interview/fact_checking.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Решение` --references--> `platform()`  [INFERRED]
  docs/adr/0020-knowledge-notifications.md → .agents/skills/jebiga/scripts/policy/portfolio.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Как проверить результат до записи` --references--> `before_result()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/__init__.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (144 total, 31 thin omitted)

### Community 0 - "knowledge.py"
Cohesion: 0.16
Nodes (25): Заявка и решение, append(), history(), accept(), brief(), catalog(), exam(), examine() (+17 more)

### Community 1 - "interview.py"
Cohesion: 0.22
Nodes (19): required(), classify(), field(), add_areas(), affected(), amend(), apply(), assess_domain() (+11 more)

### Community 2 - "checked"
Cohesion: 0.10
Nodes (57): active_methods(), add_roles(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog(), describe() (+49 more)

### Community 3 - "TestReleases"
Cohesion: 0.13
Nodes (3): run(), TestReleases, commands()

### Community 4 - "question"
Cohesion: 0.07
Nodes (38): Как задать главы, Как выбрать кадровую методику, sources(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат (+30 more)

### Community 5 - "manage_staff"
Cohesion: 0.14
Nodes (11): check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), match(), now() (+3 more)

### Community 6 - "project_trial.py"
Cohesion: 0.06
Nodes (24): Зачем нужна контрольная программа, aggregate(), changes(), demo(), demo_week(), diff(), evaluate(), expected() (+16 more)

### Community 7 - "publications.py"
Cohesion: 0.12
Nodes (22): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+14 more)

### Community 8 - "runtime.py"
Cohesion: 0.10
Nodes (35): Как добавить методологию, Как получить инструкцию, commands(), discover(), entry(), load(), manage(), metadata() (+27 more)

### Community 9 - "Registry"
Cohesion: 0.08
Nodes (12): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+4 more)

### Community 10 - "os"
Cohesion: 0.18
Nodes (5): first_prompt(), locale_candidates(), add_catalog(), build(), snapshot()

### Community 11 - "digest"
Cohesion: 0.12
Nodes (26): apply(), check(), encode(), fields(), guide(), propose(), render(), resolve() (+18 more)

### Community 12 - "re"
Cohesion: 0.17
Nodes (16): Расчёты и поручения, review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+8 more)

### Community 13 - "TestService"
Cohesion: 0.27
Nodes (3): proposal(), TestService, next_version()

### Community 14 - "relative"
Cohesion: 0.12
Nodes (16): validate(), build(), assign(), include(), listing(), manifest(), run(), source() (+8 more)

### Community 15 - "json"
Cohesion: 0.06
Nodes (8): handle(), handle(), settings(), method_report(), reviewed(), main(), packages(), render()

### Community 16 - "proof"
Cohesion: 0.12
Nodes (29): admission(), binding(), doc_task_keys(), experiment(), order(), positions(), positive(), prepare() (+21 more)

### Community 17 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 18 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 19 - "__init__.py"
Cohesion: 0.14
Nodes (22): load(), install(), prepare(), proposal(), run(), before_brief(), before_result(), dispatch() (+14 more)

### Community 20 - "plan.py"
Cohesion: 0.27
Nodes (13): assemble(), chapter(), fields(), graph(), ids(), items(), outline(), problem() (+5 more)

### Community 21 - "effectiveness.py"
Cohesion: 0.13
Nodes (22): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+14 more)

### Community 22 - "teams.py"
Cohesion: 0.11
Nodes (20): from_archive(), read(), load(), manifest(), claude_entry(), install(), module_payload(), payload() (+12 more)

### Community 25 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 26 - "governance.py"
Cohesion: 0.25
Nodes (18): portfolio(), active(), assess(), check_basis(), current(), descriptions(), gate(), has_project_facts() (+10 more)

### Community 28 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 29 - "argparse"
Cohesion: 0.25
Nodes (6): briefs(), digest(), main(), observe(), prompt(), report()

### Community 30 - "TestWorkspace"
Cohesion: 0.21
Nodes (8): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, TestWorkspace, send()

### Community 32 - "test_facts.py"
Cohesion: 0.19
Nodes (12): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+4 more)

### Community 33 - "profiles"
Cohesion: 0.05
Nodes (40): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+32 more)

### Community 34 - "audit.py"
Cohesion: 0.24
Nodes (13): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+5 more)

### Community 35 - "commands"
Cohesion: 0.19
Nodes (14): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+6 more)

### Community 37 - "service_score.py"
Cohesion: 0.18
Nodes (4): compare(), expenses(), grade(), load()

### Community 40 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 41 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 44 - "workspace.py"
Cohesion: 0.09
Nodes (34): Выбор команды, Выполнение, Работа с задачей в чате, analyse(), Basis, commands(), entry(), graph() (+26 more)

### Community 47 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 48 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 55 - "method_sources.py"
Cohesion: 0.12
Nodes (19): main(), fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+11 more)

### Community 58 - "Как собрать документы проекта"
Cohesion: 0.12
Nodes (11): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор, Document (+3 more)

### Community 59 - "Как подключить свой модуль правил"
Cohesion: 0.13
Nodes (13): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить актуальность записи (+5 more)

### Community 60 - "Directory"
Cohesion: 0.43
Nodes (3): Directory, profile(), require_available()

### Community 61 - "method"
Cohesion: 0.10
Nodes (39): method(), finance, Безубыточность и запас прочности, Платёжный календарь и перенос остатков, Базовая смета и прогноз до завершения, Простой и дисконтированный срок окупаемости, Чистая приведённая стоимость проекта, Финансовая модель по факторам объёма и цены (+31 more)

### Community 62 - "README.md"
Cohesion: 0.10
Nodes (20): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом, Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа (+12 more)

### Community 63 - "decision"
Cohesion: 0.05
Nodes (47): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+39 more)

### Community 65 - "qualification.py"
Cohesion: 0.16
Nodes (14): commands(), bind(), check(), exact(), grant(), link(), run(), summary() (+6 more)

### Community 66 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 67 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 68 - "extensions.md"
Cohesion: 0.12
Nodes (14): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+6 more)

### Community 69 - "page"
Cohesion: 0.23
Nodes (6): page(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 70 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 71 - "context"
Cohesion: 0.07
Nodes (33): Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников (+25 more)

### Community 72 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 73 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 74 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 75 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 76 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 77 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 78 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 79 - "Как команда обновляет методики"
Cohesion: 0.33
Nodes (6): Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате

### Community 80 - "text"
Cohesion: 0.20
Nodes (18): check_conditions(), current_files(), day(), gate(), guard(), open_claim(), participant(), require_refs() (+10 more)

### Community 81 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 82 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 83 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 84 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 85 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 86 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 87 - "fact_checks.py"
Cohesion: 0.16
Nodes (17): active(), attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest() (+9 more)

### Community 89 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 90 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 91 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 92 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 93 - "Все 75 сценариев"
Cohesion: 0.29
Nodes (7): Все 75 сценариев, Вход на выставку перенесли. Можно печатать билеты?, Выставка, Планетарий, Пункт выдачи, Что будет в других проектах, Что показали три учебных проекта

### Community 94 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 95 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 96 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 97 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 98 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 99 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 100 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 101 - "describe"
Cohesion: 0.20
Nodes (14): describe(), audit, coordination, engineering, execution, marketing, methodology, planning (+6 more)

### Community 102 - "Источники методик JEBIGA"
Cohesion: 0.33
Nodes (6): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление, Финансы

### Community 103 - "Стоит ли проводить мастерскую на фестивале"
Cohesion: 0.40
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 105 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 106 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 107 - "hashlib"
Cohesion: 0.24
Nodes (11): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), method(), method_context(), method_file() (+3 more)

### Community 109 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 110 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 111 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 112 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 113 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 114 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 115 - "fact-checking.md"
Cohesion: 0.33
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 116 - "Как финансовая команда проверяет решение"
Cohesion: 0.40
Nodes (5): Как проверить повторяемость, Как проходит проверка, Как финансовая команда проверяет решение, Кто входит в команду, Справочник методик

### Community 118 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 119 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 120 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 121 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 122 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 123 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 124 - "ADR-0029. Обязательные методики профиля и проверка финансовых решений"
Cohesion: 0.50
Nodes (4): ADR-0029. Обязательные методики профиля и проверка финансовых решений, Последствия, Причина, Решение

### Community 125 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 126 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 129 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 130 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 131 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), search()

### Community 133 - "Как включить сверку"
Cohesion: 0.33
Nodes (4): Как включить сверку, Как выбрать методику, Проверка источников методик, unavailable()

### Community 135 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 137 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 138 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 139 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 140 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 141 - "ADR-0028. Совместная оценка участия исполнителя"
Cohesion: 0.50
Nodes (4): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение

## Knowledge Gaps
- **57 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+52 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 685 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `method()` connect `method` to `qualification.py`, `fact_checking`, `management_methods`, `digest`, `relative`, `json`, `plan.py`, `effectiveness.py`, `governance.py`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _57 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `checked` be split into smaller, more focused modules?**
  _Cohesion score 0.10403863037752414 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `knowledge.py` to `Работа с JEBIGA`, `Кадровая служба команды`, `extensions.md`, `context`, `Разработка JEBIGA`, `digest`, `workspace.py`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Закупки и поддержка клиентов в сравнении с Codex`, `effectiveness.py`, `README.md`, `Как подключить свой модуль правил`, `TestWorkspace`, `decision`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.13225371120107962 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `knowledge.py`, `question`, `manage_staff`, `publications.py`, `runtime.py`, `digest`, `re`, `relative`, `proof`, `__init__.py`, `plan.py`, `effectiveness.py`, `teams.py`, `governance.py`, `audit.py`, `workspace.py`, `Directory`, `decision`, `qualification.py`, `context`, `agent_brief`, `text`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._