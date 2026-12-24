# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2339 nodes · 6603 edges · 148 communities (118 shown, 30 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 356 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- manage_staff
- json
- checked
- compose.py
- question
- Registry
- runtime.py
- publications.py
- Effectiveness
- TestService
- _api.py
- proof
- role_comparison.py
- workspace.py
- re
- qualification.py
- text
- effectiveness.py
- knowledge.py
- amend
- method_sources.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- fact_checks.py
- governance.py
- project_score.py
- ManagementTests
- TestQualification
- Как собрать документы проекта
- TestWorkspace
- finance_score.py
- portfolio.py
- TestBudget
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- audit.py
- commands
- TestSelection
- manifest.json
- AdapterTests
- TestPublications
- method
- Разработка JEBIGA
- interview_benchmark.py
- Модуль управления
- ProviderTests
- StaffMethods
- argparse
- __init__.py
- interview.py
- service_score.py
- ChatTests
- FinanceTests
- ServiceReviewTests
- interface
- decision
- context
- TestBuildRelease
- language_prompt.py
- test_knowledge.py
- TransportTests
- profiles
- plan.py
- ServiceScoreTests
- TestFigures
- WorkshopTests
- Что меняют инструкции специалиста JEBIGA
- README.md
- digest
- teams.py
- Работа с JEBIGA
- Кадровая служба команды
- Сотрудники проекта и назначения в команду
- Как подключить свой модуль правил
- runtime.md
- Как работает JEBIGA
- agent_brief
- ADR-0001. Независимость JEBIGA Core от состава команды
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- test_facts.py
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Что получилось на каждом этапе
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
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
- finance
- 0028-joint-review.md
- fact-checking.md
- project_trial.py
- describe
- Team
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- Как проверить опыт
- Как финансовая команда проверяет решение
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- .setUp
- Как испытать независимого аудитора
- chat-start.md
- counts
- Project
- Как команда обновляет методики
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- TestAudit
- PackageTests
- Как создать и подключить свой адаптер
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- Свои агенты и компетенции
- ProportionalTests
- grok.py
- Независимый аудит проекта
- Независимая проверка расчётов
- unavailable
- Как запустить JEBIGA в своём чате
- markdown
- Пакеты методик
- Когда подключать модель к JEBIGA
- Протокол сравнения на проектах с изменениями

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
- `Язык` --references--> `prompt()`  [INFERRED]
  .agents/skills/jebiga/SKILL.md → tools/role_comparison.py
- `Как проверить расчёты` --references--> `seconds()`  [INFERRED]
  docs/finance-trial/README.md → tools/role_comparison.py
- `Как проверить актуальность записи` --references--> `memory()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Сравнение по функциям` --references--> `resources()`  [INFERRED]
  docs/comparison/README.md → .agents/skills/jebiga/scripts/policy/plan.py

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
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (148 total, 30 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.14
Nodes (3): TestReleases, commands(), verify()

### Community 1 - "manage_staff"
Cohesion: 0.10
Nodes (15): install(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), alert(), alternative() (+7 more)

### Community 2 - "json"
Cohesion: 0.06
Nodes (10): handle(), save(), handle(), settings(), method_report(), reviewed(), TestAuditRules, add_catalog() (+2 more)

### Community 3 - "checked"
Cohesion: 0.10
Nodes (60): Протокол адаптера, active_methods(), add_roles(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+52 more)

### Community 4 - "compose.py"
Cohesion: 0.13
Nodes (16): validate(), build(), assign(), include(), listing(), manifest(), run(), source() (+8 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (34): 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Интервью JEBIGA, Как выбрать области проверки (+26 more)

### Community 6 - "Registry"
Cohesion: 0.11
Nodes (4): Registry, failures(), Requirements, basis()

### Community 7 - "runtime.py"
Cohesion: 0.08
Nodes (45): Как назначить финансовое задание, Как принять расчёт, От вопроса к заданию, Пример подбора для расчёта цены, Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API (+37 more)

### Community 8 - "publications.py"
Cohesion: 0.10
Nodes (27): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+19 more)

### Community 9 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 10 - "TestService"
Cohesion: 0.25
Nodes (3): run(), TestService, next_version()

### Community 11 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 12 - "proof"
Cohesion: 0.19
Nodes (17): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+9 more)

### Community 13 - "role_comparison.py"
Cohesion: 0.27
Nodes (7): briefs(), digest(), main(), observe(), prompt(), report(), seconds()

### Community 14 - "workspace.py"
Cohesion: 0.10
Nodes (31): Выбор команды, Выполнение, Работа с задачей в чате, require_refs(), publish(), Basis, commands(), database() (+23 more)

### Community 15 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 16 - "qualification.py"
Cohesion: 0.17
Nodes (16): commands(), before_brief(), bind(), catalog(), check(), exact(), get(), grant() (+8 more)

### Community 17 - "text"
Cohesion: 0.22
Nodes (17): experiment(), check_conditions(), current_files(), day(), guard(), open_claim(), participant(), review() (+9 more)

### Community 18 - "effectiveness.py"
Cohesion: 0.21
Nodes (16): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+8 more)

### Community 19 - "knowledge.py"
Cohesion: 0.15
Nodes (25): Заявка и решение, append(), history(), accept(), brief(), exam(), examine(), pending() (+17 more)

### Community 20 - "amend"
Cohesion: 0.22
Nodes (17): required(), classify(), field(), add_areas(), amend(), apply(), assess_domain(), expert_admission() (+9 more)

### Community 21 - "method_sources.py"
Cohesion: 0.15
Nodes (10): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+2 more)

### Community 24 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 25 - "fact_checks.py"
Cohesion: 0.19
Nodes (16): active(), attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest() (+8 more)

### Community 26 - "governance.py"
Cohesion: 0.16
Nodes (27): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+19 more)

### Community 27 - "project_score.py"
Cohesion: 0.18
Nodes (10): Подключение модели, aggregate(), changes(), demo(), demo_week(), diff(), evaluate(), expected() (+2 more)

### Community 29 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 30 - "Как собрать документы проекта"
Cohesion: 0.09
Nodes (14): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+6 more)

### Community 31 - "TestWorkspace"
Cohesion: 0.21
Nodes (8): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, TestWorkspace, send()

### Community 32 - "finance_score.py"
Cohesion: 0.14
Nodes (20): Как проверить расчёты, Как проходило испытание, Помогает ли постоянная финансовая команда точнее считать цены?, Почему в заказе P28 выбрали 1554 при лимите 1555, Проверка по заказам, Расход токенов и время вызовов, Сколько заказов рассчитали верно, batches() (+12 more)

### Community 33 - "portfolio.py"
Cohesion: 0.20
Nodes (10): assess(), assignments(), deliver(), dependencies(), impact(), project(), qualifications(), received() (+2 more)

### Community 36 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.40
Nodes (5): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ

### Community 38 - "audit.py"
Cohesion: 0.27
Nodes (11): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+3 more)

### Community 39 - "commands"
Cohesion: 0.19
Nodes (14): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+6 more)

### Community 41 - "manifest.json"
Cohesion: 0.15
Nodes (12): admission.txt, calls.json, financial_controller-trial.txt, financial_controller.txt, orders.json, pricing_analyst-trial.txt, pricing_analyst.txt, protocol.md (+4 more)

### Community 44 - "method"
Cohesion: 0.07
Nodes (52): method(), fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений (+44 more)

### Community 45 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 46 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 47 - "Модуль управления"
Cohesion: 0.12
Nodes (11): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как менеджер и кадровая служба оценивают участие, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления (+3 more)

### Community 50 - "argparse"
Cohesion: 0.21
Nodes (10): check(), focus_keys(), known(), read(), recommend(), text(), words(), main() (+2 more)

### Community 51 - "__init__.py"
Cohesion: 0.12
Nodes (18): Directory, gate(), before_result(), check_team_methods(), dispatch(), prepare_run(), prepare_team(), qualify() (+10 more)

### Community 52 - "interview.py"
Cohesion: 0.24
Nodes (13): Запись, diagram(), encode(), main(), method(), method_context(), method_file(), profile_catalog() (+5 more)

### Community 53 - "service_score.py"
Cohesion: 0.18
Nodes (4): compare(), expenses(), grade(), load()

### Community 56 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 57 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 58 - "decision"
Cohesion: 0.07
Nodes (32): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 4. Передайте результаты исследования, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, Выбор подхода (+24 more)

### Community 59 - "context"
Cohesion: 0.09
Nodes (27): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA, Выбор действия, Язык (+19 more)

### Community 62 - "test_knowledge.py"
Cohesion: 0.18
Nodes (7): page(), proposal(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 64 - "profiles"
Cohesion: 0.05
Nodes (44): profiles(), leadership, management_practice, jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer (+36 more)

### Community 65 - "plan.py"
Cohesion: 0.20
Nodes (19): assemble(), chapter(), current(), encode(), graph(), ids(), items(), outline() (+11 more)

### Community 70 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 71 - "README.md"
Cohesion: 0.08
Nodes (22): Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа, Правила сравнения до получения ответов, Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале (+14 more)

### Community 72 - "digest"
Cohesion: 0.17
Nodes (15): prepare(), proposal(), run(), apply(), check(), encode(), fields(), propose() (+7 more)

### Community 73 - "teams.py"
Cohesion: 0.10
Nodes (21): from_archive(), read(), from_folder(), load(), manifest(), claude_entry(), install(), module_payload() (+13 more)

### Community 74 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 75 - "Кадровая служба команды"
Cohesion: 0.09
Nodes (21): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+13 more)

### Community 76 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 77 - "Как подключить свой модуль правил"
Cohesion: 0.15
Nodes (11): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как проверить актуальность записи, Как связать решение с памятью (+3 more)

### Community 78 - "runtime.md"
Cohesion: 0.25
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 79 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 80 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 81 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 82 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 83 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 84 - "test_facts.py"
Cohesion: 0.19
Nodes (12): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+4 more)

### Community 85 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 86 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 87 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 88 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 89 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 90 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 91 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 92 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 93 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 94 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 95 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 96 - "Все 75 сценариев"
Cohesion: 0.29
Nodes (7): Все 75 сценариев, Вход на выставку перенесли. Можно печатать билеты?, Выставка, Планетарий, Пункт выдачи, Что будет в других проектах, Что показали три учебных проекта

### Community 97 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 98 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 99 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 100 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 101 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 102 - "finance"
Cohesion: 0.12
Nodes (17): finance, Безубыточность и запас прочности, Платёжный календарь и перенос остатков, Базовая смета и прогноз до завершения, Простой и дисконтированный срок окупаемости, Чистая приведённая стоимость проекта, Финансовая модель по факторам объёма и цены, План и факт при разном объёме работ (+9 more)

### Community 103 - "0028-joint-review.md"
Cohesion: 0.18
Nodes (8): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение, ADR-0029. Обязательные методики профиля и проверка финансовых решений, Последствия, Причина, Решение

### Community 104 - "fact-checking.md"
Cohesion: 0.11
Nodes (14): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите (+6 more)

### Community 105 - "project_trial.py"
Cohesion: 0.24
Nodes (10): view(), compact(), digest(), main(), manifest(), observe(), schema(), session() (+2 more)

### Community 106 - "describe"
Cohesion: 0.20
Nodes (14): describe(), audit, coordination, engineering, execution, marketing, methodology, planning (+6 more)

### Community 108 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 109 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 110 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 111 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 112 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 113 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 114 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 115 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 116 - "Как проверить опыт"
Cohesion: 0.20
Nodes (9): Зачем нужна контрольная программа, Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз, simple() (+1 more)

### Community 117 - "Как финансовая команда проверяет решение"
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

### Community 124 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 126 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 129 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 131 - "Как команда обновляет методики"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 132 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 135 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение своего API, Пробное задание, Создание, Установка

### Community 136 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 137 - "Свои агенты и компетенции"
Cohesion: 0.33
Nodes (6): Где искать готовые решения, Как добавить методику, Как назначить экспертизу, Как определить и проверить компетенцию, Как создать агента, Свои агенты и компетенции

### Community 140 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 141 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 142 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 143 - "Как запустить JEBIGA в своём чате"
Cohesion: 0.40
Nodes (5): Если чат открывает локальный проект, Если чат принимает ZIP и выполняет Python, Если чат принимает только текст, Как запустить JEBIGA в своём чате, Когда нужен отдельный ключ

### Community 145 - "Пакеты методик"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 146 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

### Community 147 - "Протокол сравнения на проектах с изменениями"
Cohesion: 0.50
Nodes (4): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом

## Knowledge Gaps
- **57 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+52 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 711 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestReleases` connect `TestReleases` to `json`, `question`, `TestAudit`, `Effectiveness`, `TestService`, `ProportionalTests`, `.setUp`, `test_knowledge.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _57 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.1356382978723404 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `method` to `json`, `compose.py`, `finance`, `digest`, `qualification.py`, `text`, `effectiveness.py`, `governance.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Should `manage_staff` be split into smaller, more focused modules?**
  _Cohesion score 0.09639953542392567 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `manage_staff`, `json`, `compose.py`, `question`, `runtime.py`, `publications.py`, `proof`, `workspace.py`, `re`, `qualification.py`, `text`, `effectiveness.py`, `knowledge.py`, `governance.py`, `portfolio.py`, `audit.py`, `__init__.py`, `decision`, `plan.py`, `digest`, `teams.py`, `agent_brief`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._