# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2226 nodes · 6367 edges · 148 communities (116 shown, 32 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 338 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- manage_staff
- pathlib
- jebiga.py
- connections.py
- question
- publications.py
- Registry
- qualification.py
- text
- TestWorkspace
- audit.py
- proof
- TestService
- _api.py
- workspace.py
- Effectiveness
- re
- teams.py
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
- fact_checks.py
- Как команда обновляет методики
- digest
- project_trial.py
- runtime.py
- __init__.py
- service_score.py
- TestSelection
- AdapterTests
- TestPublications
- PackageTests
- interview_benchmark.py
- README.md
- ProviderTests
- StaffMethods
- CONCEPT.md
- Работа с JEBIGA
- ServiceReviewTests
- revision
- interface
- TestBuildRelease
- continuity/README.md
- TransportTests
- json
- test_facts.py
- TestFigures
- method
- effectiveness.py
- TestBudget
- Разработка JEBIGA
- context
- Как работает JEBIGA
- .staffed_project
- profiles
- Кадровая служба команды
- checked
- role_comparison.py
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- test_analysis.py
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- agent_brief
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- install.py
- TestAudit
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- compose.py
- ProportionalTests
- read_profile
- tomllib
- language_prompt.py
- Журнал изменений JEBIGA
- page
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- hashlib
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- counts
- Как JEBIGA проверяет факты
- Источники методик JEBIGA
- TestComposition
- adapter_catalog.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- project_score.py
- InvalidLanguageCode
- decision
- Как проходит интервью
- Как испытать независимого аудитора
- chat-start.md
- relative
- Как проверить опыт
- Project
- timeline
- selection.py
- techniques.py
- Управление проектом
- Что получилось на каждом этапе
- ChatTests
- team_catalog
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- grok.py
- Team
- unavailable
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0026. Когда можно использовать прежние оценки
- Стоит ли проводить мастерскую на фестивале
- markdown
- ADR-0023. Оценка решений кадровой службы
- ADR-0028. Совместная оценка участия исполнителя
- TestAuditRules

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
- `2. Зарегистрируйте утверждение` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/facts.md → tests/test_knowledge.py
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
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (148 total, 32 thin omitted)

### Community 1 - "manage_staff"
Cohesion: 0.12
Nodes (12): Directory, latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), examine(), match() (+4 more)

### Community 2 - "pathlib"
Cohesion: 0.14
Nodes (3): invoke(), build(), snapshot()

### Community 3 - "jebiga.py"
Cohesion: 0.19
Nodes (26): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), include_extensions(), index() (+18 more)

### Community 4 - "connections.py"
Cohesion: 0.22
Nodes (17): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+9 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (38): Как выбрать кадровую методику, guide(), sources(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат (+30 more)

### Community 6 - "publications.py"
Cohesion: 0.09
Nodes (30): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+22 more)

### Community 7 - "Registry"
Cohesion: 0.10
Nodes (6): gate(), require_refs(), Registry, failures(), Requirements, basis()

### Community 8 - "qualification.py"
Cohesion: 0.13
Nodes (16): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+8 more)

### Community 9 - "text"
Cohesion: 0.16
Nodes (25): check_conditions(), current_files(), day(), guard(), open_claim(), participant(), review(), rows() (+17 more)

### Community 10 - "TestWorkspace"
Cohesion: 0.21
Nodes (8): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, TestWorkspace, send()

### Community 11 - "audit.py"
Cohesion: 0.25
Nodes (9): check_report(), current(), decide(), finish(), materials(), prepare(), reviews(), run() (+1 more)

### Community 12 - "proof"
Cohesion: 0.19
Nodes (17): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+9 more)

### Community 13 - "TestService"
Cohesion: 0.25
Nodes (3): run(), TestService, next_version()

### Community 14 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 15 - "workspace.py"
Cohesion: 0.06
Nodes (50): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как менеджер и кадровая служба оценивают участие, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления (+42 more)

### Community 16 - "Effectiveness"
Cohesion: 0.21
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 17 - "re"
Cohesion: 0.15
Nodes (20): assess(), preview(), propose(), review_result(), calculation(), number(), calculations(), confirm() (+12 more)

### Community 18 - "teams.py"
Cohesion: 0.21
Nodes (12): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_chat(), build_components(), build_core() (+4 more)

### Community 19 - "method_sources.py"
Cohesion: 0.11
Nodes (12): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+4 more)

### Community 21 - "knowledge.py"
Cohesion: 0.18
Nodes (21): Заявка и решение, accept(), brief(), catalog(), pending(), process(), run(), run_trial() (+13 more)

### Community 23 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 24 - "governance.py"
Cohesion: 0.15
Nodes (27): gate(), admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions() (+19 more)

### Community 25 - "plan.py"
Cohesion: 0.20
Nodes (20): Как задать главы, assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+12 more)

### Community 26 - "interview.py"
Cohesion: 0.23
Nodes (20): required(), classify(), field(), add_areas(), amend(), apply(), assess(), assess_domain() (+12 more)

### Community 28 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 29 - "Как собрать документы проекта"
Cohesion: 0.12
Nodes (11): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор, Document (+3 more)

### Community 30 - "fact_checks.py"
Cohesion: 0.17
Nodes (15): active(), attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest() (+7 more)

### Community 31 - "Как команда обновляет методики"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 32 - "digest"
Cohesion: 0.12
Nodes (26): Расчёты и поручения, Что спрашивать у заказчика, append(), apply(), check(), encode(), fields(), history() (+18 more)

### Community 33 - "project_trial.py"
Cohesion: 0.30
Nodes (8): compact(), digest(), main(), manifest(), observe(), schema(), session(), ask()

### Community 34 - "runtime.py"
Cohesion: 0.18
Nodes (13): Как добавить методологию, Как получить инструкцию, blocked(), describe(), dispatch(), output(), profile(), receipt() (+5 more)

### Community 35 - "__init__.py"
Cohesion: 0.13
Nodes (24): load(), install(), prepare(), proposal(), run(), before_brief(), before_result(), check_team_methods() (+16 more)

### Community 36 - "service_score.py"
Cohesion: 0.09
Nodes (6): ServiceScoreTests, WorkshopTests, compare(), expenses(), grade(), load()

### Community 41 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 43 - "README.md"
Cohesion: 0.08
Nodes (25): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+17 more)

### Community 46 - "CONCEPT.md"
Cohesion: 0.22
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 47 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 48 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 49 - "revision"
Cohesion: 0.10
Nodes (21): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски (+13 more)

### Community 50 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 53 - "continuity/README.md"
Cohesion: 0.15
Nodes (12): Выставка, Планетарий, Пункт выдачи, Что можно выпускать?, Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом (+4 more)

### Community 56 - "test_facts.py"
Cohesion: 0.19
Nodes (12): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+4 more)

### Community 58 - "method"
Cohesion: 0.05
Nodes (71): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+63 more)

### Community 60 - "effectiveness.py"
Cohesion: 0.13
Nodes (22): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+14 more)

### Community 62 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 63 - "context"
Cohesion: 0.09
Nodes (26): api(), handle(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context() (+18 more)

### Community 64 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 66 - "profiles"
Cohesion: 0.06
Nodes (33): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+25 more)

### Community 67 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 68 - "checked"
Cohesion: 0.20
Nodes (22): active_methods(), add_roles(), assign(), assignment_lock(), execute(), language_tag(), legacy_context(), load_policy() (+14 more)

### Community 69 - "role_comparison.py"
Cohesion: 0.27
Nodes (6): briefs(), digest(), main(), observe(), prompt(), report()

### Community 70 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 71 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 72 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 73 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 74 - "test_analysis.py"
Cohesion: 0.24
Nodes (3): handle(), handle(), settings()

### Community 75 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение своего API, Пробное задание, Создание, Установка

### Community 76 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 77 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 78 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 79 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 80 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 81 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 82 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 83 - "install.py"
Cohesion: 0.36
Nodes (4): claude_entry(), install(), module_payload(), payload()

### Community 85 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 86 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 87 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 88 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 89 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 90 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 91 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 92 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 93 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 94 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 95 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 96 - "compose.py"
Cohesion: 0.14
Nodes (10): build(), assign(), include(), commands(), listing(), manifest(), run(), source() (+2 more)

### Community 98 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 99 - "tomllib"
Cohesion: 0.17
Nodes (4): main(), packages(), render(), add_catalog()

### Community 101 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 102 - "page"
Cohesion: 0.22
Nodes (7): page(), proposal(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 103 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 104 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 105 - "hashlib"
Cohesion: 0.21
Nodes (12): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), main(), method(), method_context() (+4 more)

### Community 106 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 107 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 108 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 109 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 110 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 111 - "Источники методик JEBIGA"
Cohesion: 0.40
Nodes (5): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление

### Community 113 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 114 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 115 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 116 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 117 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 118 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 119 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 120 - "project_score.py"
Cohesion: 0.29
Nodes (6): aggregate(), changes(), diff(), evaluate(), expected(), report()

### Community 122 - "decision"
Cohesion: 0.24
Nodes (10): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+2 more)

### Community 123 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 124 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 127 - "relative"
Cohesion: 0.36
Nodes (9): validate(), validate(), validate_team(), field(), from_archive(), read(), load(), manifest() (+1 more)

### Community 128 - "Как проверить опыт"
Cohesion: 0.20
Nodes (9): Зачем нужна контрольная программа, Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз, simple() (+1 more)

### Community 130 - "timeline"
Cohesion: 0.22
Nodes (5): Подключение модели, demo(), demo_table(), view(), timeline()

### Community 131 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), search()

### Community 132 - "techniques.py"
Cohesion: 0.39
Nodes (7): check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 133 - "Управление проектом"
Cohesion: 0.25
Nodes (8): Выбор подхода, Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Сборка, Согласование, Управление проектом

### Community 134 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 136 - "team_catalog"
Cohesion: 0.43
Nodes (6): git(), team_catalog(), local(), read(), register(), from_folder()

### Community 137 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 140 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 141 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 142 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 143 - "Стоит ли проводить мастерскую на фестивале"
Cohesion: 0.40
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 145 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 146 - "ADR-0028. Совместная оценка участия исполнителя"
Cohesion: 0.50
Nodes (4): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение

## Knowledge Gaps
- **50 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+45 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 664 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `digest`, `Как проверить опыт`, `Кадровая служба команды`, `Управление проектом`, `TestWorkspace`, `README.md`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `workspace.py`, `Закупки и поддержка клиентов в сравнении с Codex`, `revision`, `Работа с JEBIGA`, `continuity/README.md`, `decision`, `effectiveness.py`, `Разработка JEBIGA`, `context`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _50 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.1408199643493761 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `manage_staff`, `jebiga.py`, `connections.py`, `question`, `publications.py`, `team_catalog`, `qualification.py`, `text`, `proof`, `workspace.py`, `re`, `teams.py`, `knowledge.py`, `governance.py`, `plan.py`, `digest`, `runtime.py`, `__init__.py`, `effectiveness.py`, `agent_brief`, `compose.py`, `adapter_catalog.py`, `relative`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `manage_staff` be split into smaller, more focused modules?**
  _Cohesion score 0.1166429587482219 - nodes in this community are weakly interconnected._
- **Why does `Как проверить квалификацию исполнителя` connect `decision` to `usage.md`, `knowledge.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._