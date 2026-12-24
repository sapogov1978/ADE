# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2227 nodes · 6370 edges · 139 communities (114 shown, 25 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 338 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- manage_staff
- json
- checked
- runtime.py
- question
- publications.py
- Registry
- template
- text
- TestWorkspace
- proof
- proportional.py
- TestService
- _api.py
- workspace.py
- Effectiveness
- re
- build_release.py
- method_sources.py
- EmployeeTests
- knowledge.py
- TestJEBIGA
- TestRuntime
- governance.py
- plan.py
- interview.py
- ManagementTests
- TestQualification
- Как собрать документы проекта
- method
- profiles
- pathlib
- project_score.py
- commands
- digest
- service_score.py
- TestSelection
- AdapterTests
- TestPublications
- README.md
- interview_benchmark.py
- project_trial.py
- __init__.py
- ProviderTests
- agent_brief
- Project
- ChatTests
- ServiceReviewTests
- Как проверить опыт
- interface
- TestBuildRelease
- registry
- markdown
- TransportTests
- TestAuditRules
- Разработка JEBIGA
- test_verification.py
- workshop_score.py
- context
- Работа с JEBIGA
- extensions.md
- add_catalog
- usage.md
- effectiveness.py
- Как JEBIGA проверяет факты
- main
- Кадровая служба команды
- ADR-0023. Оценка решений кадровой службы
- TestBudget
- connections.py
- Как работает JEBIGA
- page
- revision
- teams.py
- role_comparison.py
- Как создать и подключить свой адаптер
- decision
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- adapter_catalog.py
- test_facts.py
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- portfolio.py
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- Управление проектом
- Модуль управления
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Что получилось на каждом этапе
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- install.py
- Как принять результат
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- JEBIGA-NNN
- Справочник подключений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- Что меняют инструкции специалиста JEBIGA
- Team
- Журнал изменений JEBIGA
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- workshop/README.md
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- team_catalog
- 0028-joint-review.md
- Учебный пример. Как сократить очередь на выставку
- Как испытать независимого аудитора
- chat-start.md
- timeline
- selection.py
- ADR-0005. Границы Core, общая память и обмен данными
- language_prompt.py
- Проверка фактов и повторное интервью
- Источники методик JEBIGA
- Как проходит интервью

## God Nodes (most connected - your core abstractions)
1. `checked()` - 105 edges
2. `text()` - 80 edges
3. `digest()` - 70 edges
4. `TestReleases` - 60 edges
5. `method()` - 57 edges
6. `proof()` - 48 edges
7. `profiles()` - 46 edges
8. `check_path()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как проверить актуальность записи` --references--> `memory()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Два способа выдачи` --references--> `brief()`  [INFERRED]
  docs/adr/0006-runtime-adapters.md → .agents/skills/jebiga/scripts/policy/knowledge.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (139 total, 25 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.06
Nodes (8): TestAudit, TestComposition, ProportionalTests, route(), TestReleases, commands(), verify(), StaffMethods

### Community 1 - "manage_staff"
Cohesion: 0.11
Nodes (13): Directory, check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), prepare_team(), show_staff() (+5 more)

### Community 2 - "json"
Cohesion: 0.11
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 3 - "checked"
Cohesion: 0.17
Nodes (36): active_methods(), add_roles(), assign(), catalog(), check_conflicts(), current_catalog(), describe(), extend_task() (+28 more)

### Community 4 - "runtime.py"
Cohesion: 0.23
Nodes (14): Как проверить сотрудников, blocked(), describe(), discover(), manage(), path_for(), profile(), profiles() (+6 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (35): 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись, Интервью JEBIGA (+27 more)

### Community 6 - "publications.py"
Cohesion: 0.09
Nodes (30): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+22 more)

### Community 7 - "Registry"
Cohesion: 0.11
Nodes (3): Registry, failures(), Requirements

### Community 8 - "template"
Cohesion: 0.13
Nodes (12): build(), assign(), include(), listing(), manifest(), run(), source(), read() (+4 more)

### Community 9 - "text"
Cohesion: 0.15
Nodes (27): experiment(), check_conditions(), current_files(), day(), guard(), open_claim(), participant(), review() (+19 more)

### Community 11 - "proof"
Cohesion: 0.23
Nodes (12): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+4 more)

### Community 12 - "proportional.py"
Cohesion: 0.17
Nodes (17): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+9 more)

### Community 13 - "TestService"
Cohesion: 0.30
Nodes (3): run(), TestService, next_version()

### Community 14 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 15 - "workspace.py"
Cohesion: 0.18
Nodes (21): Выполнение, dependencies(), analyse(), Basis, commands(), entry(), graph(), identifier() (+13 more)

### Community 16 - "Effectiveness"
Cohesion: 0.21
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 17 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 18 - "build_release.py"
Cohesion: 0.24
Nodes (12): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_chat(), build_components(), build_core() (+4 more)

### Community 19 - "method_sources.py"
Cohesion: 0.16
Nodes (9): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+1 more)

### Community 21 - "knowledge.py"
Cohesion: 0.14
Nodes (26): Заявка и решение, append(), history(), accept(), brief(), exam(), examine(), pending() (+18 more)

### Community 23 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 24 - "governance.py"
Cohesion: 0.15
Nodes (29): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+21 more)

### Community 25 - "plan.py"
Cohesion: 0.22
Nodes (18): Как задать главы, require_refs(), assemble(), chapter(), current(), encode(), graph(), ids() (+10 more)

### Community 26 - "interview.py"
Cohesion: 0.05
Nodes (73): Как включить сверку, required(), active(), attachments(), changed_files(), citation(), classify(), evidence() (+65 more)

### Community 28 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 29 - "Как собрать документы проекта"
Cohesion: 0.10
Nodes (13): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор, Document (+5 more)

### Community 30 - "method"
Cohesion: 0.05
Nodes (71): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+63 more)

### Community 31 - "profiles"
Cohesion: 0.06
Nodes (33): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+25 more)

### Community 32 - "pathlib"
Cohesion: 0.13
Nodes (3): invoke(), build(), snapshot()

### Community 33 - "project_score.py"
Cohesion: 0.29
Nodes (6): aggregate(), changes(), diff(), evaluate(), expected(), report()

### Community 34 - "commands"
Cohesion: 0.17
Nodes (15): commands(), commands(), commands(), commands(), commands(), commands(), commands(), result_options() (+7 more)

### Community 35 - "digest"
Cohesion: 0.14
Nodes (18): Как выбрать кадровую методику, prepare(), proposal(), run(), apply(), check(), encode(), fields() (+10 more)

### Community 36 - "service_score.py"
Cohesion: 0.20
Nodes (5): ServiceScoreTests, compare(), expenses(), grade(), load()

### Community 40 - "README.md"
Cohesion: 0.08
Nodes (24): Выставка, Планетарий, Пункт выдачи, Что можно выпускать?, Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом (+16 more)

### Community 41 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 42 - "project_trial.py"
Cohesion: 0.30
Nodes (8): compact(), digest(), main(), manifest(), observe(), schema(), session(), ask()

### Community 43 - "__init__.py"
Cohesion: 0.14
Nodes (3): main(), packages(), render()

### Community 45 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 48 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 49 - "Как проверить опыт"
Cohesion: 0.20
Nodes (9): Зачем нужна контрольная программа, Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз, simple() (+1 more)

### Community 50 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 52 - "registry"
Cohesion: 0.09
Nodes (24): api(), handle(), before_brief(), prepare_run(), qualify(), registry(), identity(), topics() (+16 more)

### Community 56 - "Разработка JEBIGA"
Cohesion: 0.10
Nodes (13): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик, Проверка универсальности (+5 more)

### Community 60 - "context"
Cohesion: 0.08
Nodes (28): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения (+20 more)

### Community 61 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 63 - "extensions.md"
Cohesion: 0.11
Nodes (16): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, Выбор команды, Работа с задачей в чате, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта (+8 more)

### Community 66 - "effectiveness.py"
Cohesion: 0.16
Nodes (19): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+11 more)

### Community 67 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 68 - "main"
Cohesion: 0.16
Nodes (14): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), legacy_context(), main(), open_task(), participants() (+6 more)

### Community 69 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 70 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 72 - "connections.py"
Cohesion: 0.29
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 73 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 74 - "page"
Cohesion: 0.22
Nodes (7): page(), proposal(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 75 - "revision"
Cohesion: 0.10
Nodes (21): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски (+13 more)

### Community 76 - "teams.py"
Cohesion: 0.19
Nodes (12): validate(), validate(), validate_team(), bind(), read_definition(), field(), from_archive(), read() (+4 more)

### Community 77 - "role_comparison.py"
Cohesion: 0.27
Nodes (6): briefs(), digest(), main(), observe(), prompt(), report()

### Community 78 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение своего API, Пробное задание, Создание, Установка

### Community 79 - "decision"
Cohesion: 0.24
Nodes (10): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+2 more)

### Community 80 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 81 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 82 - "test_facts.py"
Cohesion: 0.28
Nodes (7): admit(), claim(), fact(), finding(), review(), TestFactLibrary, TestFacts

### Community 83 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 84 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 85 - "portfolio.py"
Cohesion: 0.17
Nodes (15): Протокол адаптера, Как разобрать карточку из системы управления проектами, alert(), assess(), assignments(), deliver(), impact(), project() (+7 more)

### Community 86 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 87 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 88 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 89 - "Управление проектом"
Cohesion: 0.20
Nodes (10): Выбор подхода, Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Расчёты и поручения, Сборка, Согласование (+2 more)

### Community 90 - "Модуль управления"
Cohesion: 0.29
Nodes (7): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как менеджер и кадровая служба оценивают участие, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 91 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.13
Nodes (14): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи (+6 more)

### Community 92 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 93 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 94 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 95 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 96 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 97 - "install.py"
Cohesion: 0.36
Nodes (4): claude_entry(), install(), module_payload(), payload()

### Community 98 - "Как принять результат"
Cohesion: 0.29
Nodes (7): Как добавить методологию, Как подключить свою методику, Как получить инструкцию, Как принять результат, Как проверить исполнителя, Пакеты методик, output()

### Community 99 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 100 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 101 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 102 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 103 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 104 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 105 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 106 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 107 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 108 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 110 - "Журнал изменений JEBIGA"
Cohesion: 0.50
Nodes (4): 2026-12-21, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 111 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 112 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 113 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 114 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 115 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 116 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 117 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 118 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 119 - "workshop/README.md"
Cohesion: 0.33
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 120 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 121 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 122 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 123 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 124 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 125 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 126 - "team_catalog"
Cohesion: 0.19
Nodes (12): Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Что поручить в чате, git(), index(), team_catalog() (+4 more)

### Community 127 - "0028-joint-review.md"
Cohesion: 0.33
Nodes (4): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение

### Community 128 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 129 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 132 - "timeline"
Cohesion: 0.22
Nodes (5): Подключение модели, demo(), demo_table(), view(), timeline()

### Community 133 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), search()

### Community 134 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 136 - "Проверка фактов и повторное интервью"
Cohesion: 0.40
Nodes (5): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части

### Community 137 - "Источники методик JEBIGA"
Cohesion: 0.40
Nodes (5): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление

### Community 138 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **50 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+45 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 664 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `manage_staff`, `runtime.py`, `question`, `publications.py`, `template`, `text`, `proof`, `proportional.py`, `workspace.py`, `re`, `knowledge.py`, `governance.py`, `plan.py`, `digest`, `agent_brief`, `effectiveness.py`, `main`, `connections.py`, `teams.py`, `adapter_catalog.py`, `portfolio.py`, `Как принять результат`, `team_catalog`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _50 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.06292749658002736 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `knowledge.py` to `digest`, `Кадровая служба команды`, `README.md`, `revision`, `Что меняют инструкции специалиста JEBIGA`, `decision`, `Как проверить опыт`, `registry`, `portfolio.py`, `Разработка JEBIGA`, `Управление проектом`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `context`, `Работа с JEBIGA`, `Закупки и поддержка клиентов в сравнении с Codex`, `extensions.md`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Should `manage_staff` be split into smaller, more focused modules?**
  _Cohesion score 0.11379800853485064 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `Effectiveness`, `TestService`, `json`, `question`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._