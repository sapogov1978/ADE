# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2233 nodes · 6381 edges · 133 communities (107 shown, 26 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 339 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- jebiga.py
- connections.py
- project_trial.py
- publications.py
- Registry
- practice.py
- __init__.py
- decision
- json
- question
- text
- fact_checks.py
- Effectiveness
- _api.py
- context
- workspace.py
- knowledge.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- method_sources.py
- qualification.py
- effectiveness.py
- governance.py
- manage_staff
- proportional.py
- add_catalog
- Как собрать документы проекта
- ManagementTests
- TestQualification
- TestWorkspace
- revision
- Кадровая служба команды
- method
- digest
- CONCEPT.md
- proof
- teams.py
- runtime.py
- TestSelection
- service_score.py
- argparse
- AdapterTests
- TestPublications
- interview_benchmark.py
- ProviderTests
- StaffMethods
- pathlib
- ServiceReviewTests
- interface
- TestBuildRelease
- profiles
- TransportTests
- README.md
- plan.py
- Как JEBIGA проверяет факты
- Работа с JEBIGA
- build_release.py
- extensions.md
- main
- Как работает JEBIGA
- Что получилось на каждом этапе
- Методологии
- Как подключить свой модуль правил
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Закупки и поддержка клиентов в сравнении с Codex
- Методики кадровой службы
- Как JEBIGA подбирает команду
- install.py
- ChatTests
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- checked
- Все 75 сценариев
- Как команда управляет проектом
- JEBIGA-NNN
- agent_brief
- Справочник подключений JEBIGA
- Журнал изменений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- compose.py
- interview.py
- read_profile
- language_prompt.py
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- hashlib
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- counts
- selection.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- workshop_score.py
- plan/README.md
- Как испытать независимого аудитора
- TestAuditRules
- chat-start.md
- Как команда обновляет методики
- techniques.py
- shutil
- team_catalog
- Разработка JEBIGA
- PackageTests
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- grok.py
- unavailable
- ADR-0026. Когда можно использовать прежние оценки
- Источники методик JEBIGA
- Стоит ли проводить мастерскую на фестивале
- test_verification.py
- ADR-0023. Оценка решений кадровой службы
- ADR-0028. Совместная оценка участия исполнителя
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
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Как проверить актуальность записи` --references--> `memory()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Два способа выдачи` --references--> `brief()`  [INFERRED]
  docs/adr/0006-runtime-adapters.md → .agents/skills/jebiga/scripts/policy/knowledge.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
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
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (133 total, 26 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.06
Nodes (19): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+11 more)

### Community 1 - "jebiga.py"
Cohesion: 0.19
Nodes (19): add_roles(), catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), index() (+11 more)

### Community 2 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 4 - "project_trial.py"
Cohesion: 0.05
Nodes (32): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+24 more)

### Community 5 - "publications.py"
Cohesion: 0.09
Nodes (30): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+22 more)

### Community 6 - "Registry"
Cohesion: 0.10
Nodes (5): Registry, failures(), Requirements, visit(), basis()

### Community 7 - "practice.py"
Cohesion: 0.13
Nodes (27): check_conditions(), current_files(), day(), gate(), guard(), open_claim(), participant(), require_refs() (+19 more)

### Community 8 - "__init__.py"
Cohesion: 0.13
Nodes (24): load(), install(), prepare(), proposal(), run(), before_brief(), before_result(), check_team_methods() (+16 more)

### Community 9 - "decision"
Cohesion: 0.07
Nodes (29): Выбор подхода, Если основание изменилось, Исполнение, Проверка при сдаче, Проверка улучшений, Расчёты и поручения, Сборка, Согласование (+21 more)

### Community 11 - "question"
Cohesion: 0.07
Nodes (38): Как выбрать кадровую методику, guide(), sources(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат (+30 more)

### Community 12 - "text"
Cohesion: 0.17
Nodes (24): plan(), experiment(), assess(), preview(), propose(), run(), review_result(), text() (+16 more)

### Community 13 - "fact_checks.py"
Cohesion: 0.15
Nodes (18): active(), attachments(), changed_files(), citation(), classify(), evidence(), inline(), replace() (+10 more)

### Community 14 - "Effectiveness"
Cohesion: 0.20
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 15 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 16 - "context"
Cohesion: 0.07
Nodes (33): Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников (+25 more)

### Community 17 - "workspace.py"
Cohesion: 0.08
Nodes (40): Выбор команды, Выполнение, Работа с задачей в чате, Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления (+32 more)

### Community 18 - "knowledge.py"
Cohesion: 0.14
Nodes (25): Заявка и решение, append(), history(), accept(), brief(), catalog(), exam(), examine() (+17 more)

### Community 21 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 22 - "method_sources.py"
Cohesion: 0.13
Nodes (12): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+4 more)

### Community 23 - "qualification.py"
Cohesion: 0.12
Nodes (16): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+8 more)

### Community 24 - "effectiveness.py"
Cohesion: 0.11
Nodes (25): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Как сопоставить испытание с приёмкой, check_plan(), collect(), criteria(), evidence() (+17 more)

### Community 25 - "governance.py"
Cohesion: 0.15
Nodes (23): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+15 more)

### Community 26 - "manage_staff"
Cohesion: 0.12
Nodes (11): Directory, latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), alert(), now() (+3 more)

### Community 27 - "proportional.py"
Cohesion: 0.15
Nodes (19): current_file(), history(), impact(), is_manager(), joint(), match(), record(), review() (+11 more)

### Community 29 - "Как собрать документы проекта"
Cohesion: 0.12
Nodes (11): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор, Document (+3 more)

### Community 31 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 32 - "TestWorkspace"
Cohesion: 0.18
Nodes (5): reviewed(), run(), TestBudget, TestWorkspace, send()

### Community 33 - "revision"
Cohesion: 0.11
Nodes (20): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски (+12 more)

### Community 34 - "Кадровая служба команды"
Cohesion: 0.14
Nodes (14): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды, Как закрыть независимую проверку, Как получить недостающую экспертизу, Как поступить по результатам подбора (+6 more)

### Community 35 - "method"
Cohesion: 0.05
Nodes (71): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+63 more)

### Community 36 - "digest"
Cohesion: 0.13
Nodes (22): apply(), check(), encode(), fields(), propose(), render(), resolve(), revise() (+14 more)

### Community 37 - "CONCEPT.md"
Cohesion: 0.22
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 38 - "proof"
Cohesion: 0.30
Nodes (11): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+3 more)

### Community 39 - "teams.py"
Cohesion: 0.20
Nodes (11): validate(), validate(), validate_team(), field(), from_archive(), read(), load(), manifest() (+3 more)

### Community 40 - "runtime.py"
Cohesion: 0.17
Nodes (20): Как добавить методологию, Как получить инструкцию, commands(), blocked(), commands(), describe(), discover(), dispatch() (+12 more)

### Community 42 - "service_score.py"
Cohesion: 0.18
Nodes (5): ServiceScoreTests, compare(), expenses(), grade(), load()

### Community 43 - "argparse"
Cohesion: 0.18
Nodes (9): main(), packages(), render(), briefs(), digest(), main(), observe(), prompt() (+1 more)

### Community 47 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 51 - "ServiceReviewTests"
Cohesion: 0.50
Nodes (4): ServiceReviewTests, evaluate(), impact(), recommend()

### Community 52 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 55 - "profiles"
Cohesion: 0.06
Nodes (33): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+25 more)

### Community 58 - "README.md"
Cohesion: 0.10
Nodes (20): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом, Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа (+12 more)

### Community 59 - "plan.py"
Cohesion: 0.24
Nodes (16): Как задать главы, assemble(), chapter(), current(), encode(), graph(), ids(), items() (+8 more)

### Community 60 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 61 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 62 - "build_release.py"
Cohesion: 0.22
Nodes (12): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_chat(), build_components(), build_core() (+4 more)

### Community 63 - "extensions.md"
Cohesion: 0.12
Nodes (14): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+6 more)

### Community 64 - "main"
Cohesion: 0.24
Nodes (9): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), project_language(), set_language(), show_context() (+1 more)

### Community 65 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 66 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 67 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 68 - "Как подключить свой модуль правил"
Cohesion: 0.13
Nodes (13): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить актуальность записи (+5 more)

### Community 69 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 70 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 71 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 72 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.09
Nodes (20): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду (+12 more)

### Community 73 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 74 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 75 - "Закупки и поддержка клиентов в сравнении с Codex"
Cohesion: 0.25
Nodes (8): Закупки и поддержка клиентов в сравнении с Codex, Как изменились решения, Как проверить, Куда ушли токены повторной серии, Сколько стоил весь процесс, Условия сравнения, Что делают службы, Что пришлось исправить

### Community 76 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 77 - "Как JEBIGA подбирает команду"
Cohesion: 0.25
Nodes (8): Два примера, Зачем нужен ещё один участник, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 78 - "install.py"
Cohesion: 0.36
Nodes (4): claude_entry(), install(), module_payload(), payload()

### Community 80 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 81 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 82 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 83 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 84 - "checked"
Cohesion: 0.23
Nodes (21): active_methods(), assign(), extend_task(), install_pack(), installed_entries(), latest_version(), legacy_context(), load_policy() (+13 more)

### Community 85 - "Все 75 сценариев"
Cohesion: 0.29
Nodes (7): Все 75 сценариев, Вход на выставку перенесли. Можно печатать билеты?, Выставка, Планетарий, Пункт выдачи, Что будет в других проектах, Что показали три учебных проекта

### Community 86 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 87 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 88 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 89 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 90 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 91 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 92 - "compose.py"
Cohesion: 0.14
Nodes (10): build(), assign(), include(), commands(), listing(), manifest(), run(), source() (+2 more)

### Community 93 - "interview.py"
Cohesion: 0.26
Nodes (17): required(), field(), add_areas(), amend(), apply(), assess_domain(), expert_admission(), invalidate() (+9 more)

### Community 94 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 96 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 97 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 98 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 99 - "hashlib"
Cohesion: 0.21
Nodes (12): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), main(), method(), method_context() (+4 more)

### Community 100 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 101 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 102 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 103 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 104 - "selection.py"
Cohesion: 0.24
Nodes (4): alternative(), combinations(), search(), match()

### Community 105 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 106 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 107 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 108 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 109 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 110 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 112 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 113 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 117 - "Как команда обновляет методики"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 118 - "techniques.py"
Cohesion: 0.39
Nodes (7): check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 119 - "shutil"
Cohesion: 0.36
Nodes (3): handle(), handle(), settings()

### Community 120 - "team_catalog"
Cohesion: 0.36
Nodes (7): git(), team_catalog(), local(), read(), register(), from_folder(), Как пополнить каталог

### Community 121 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 123 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 125 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 126 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 127 - "Источники методик JEBIGA"
Cohesion: 0.40
Nodes (5): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление

### Community 128 - "Стоит ли проводить мастерскую на фестивале"
Cohesion: 0.40
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 130 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 131 - "ADR-0028. Совместная оценка участия исполнителя"
Cohesion: 0.50
Nodes (4): ADR-0028. Совместная оценка участия исполнителя, Где применять, Причина, Решение

### Community 132 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **50 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+45 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 667 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `revision`, `Кадровая служба команды`, `digest`, `Как подключить свой модуль правил`, `decision`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Закупки и поддержка клиентов в сравнении с Codex`, `context`, `workspace.py`, `effectiveness.py`, `Разработка JEBIGA`, `README.md`, `Работа с JEBIGA`, `extensions.md`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _50 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.05554386703134862 - nodes in this community are weakly interconnected._
- **Why does `reviewed()` connect `TestWorkspace` to `TestReleases`, `json`, `pathlib`, `EmployeeTests`, `TestRuntime`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `project_trial.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05254237288135593 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `jebiga.py`, `connections.py`, `publications.py`, `practice.py`, `__init__.py`, `question`, `text`, `context`, `workspace.py`, `knowledge.py`, `qualification.py`, `governance.py`, `manage_staff`, `proportional.py`, `digest`, `proof`, `teams.py`, `runtime.py`, `plan.py`, `main`, `agent_brief`, `compose.py`, `team_catalog`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._