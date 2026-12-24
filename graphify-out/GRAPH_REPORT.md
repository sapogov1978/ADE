# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2040 nodes · 5969 edges · 127 communities (94 shown, 33 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 327 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- interview.py
- checked
- knowledge.py
- text
- question
- Registry
- runtime.py
- publications.py
- __init__.py
- pathlib
- teams.py
- profiles
- governance.py
- _api.py
- json
- re
- build_release.py
- commands
- EmployeeTests
- TestJEBIGA
- TestRuntime
- manage_staff
- Effectiveness
- Roster
- ManagementTests
- TestQualification
- role_comparison.py
- TestWorkspace
- TestBudget
- test_facts.py
- proof
- TestSelection
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- StaffMethods
- ChatTests
- interface
- TestBuildRelease
- workspace.py
- Team
- TransportTests
- jebiga.py
- test_audit.py
- TestFigures
- page
- context
- Как собрать документы проекта
- digest
- agent_brief
- extensions.md
- README.md
- Как JEBIGA проверяет факты
- Работа с JEBIGA
- Кадровая служба команды
- qualification.py
- Как работает JEBIGA
- Как создать и подключить свой адаптер
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Управление проектом
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- Как команда обновляет методики
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- JEBIGA-NNN
- management_methods
- revision
- method
- ADR-0001. Независимость JEBIGA Core от состава команды
- Что меняют инструкции специалиста JEBIGA
- .staffed_project
- api
- plan.py
- ADR-0009. Независимый аудит проекта и решение заказчика
- CONCEPT.md
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- method_sources.py
- decision
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- TestService
- describe
- counts
- compose.py
- fact_checking
- ADR-0023. Оценка решений кадровой службы
- ADR-0024. Полномочия и приёмка работ
- Учебный пример. Как сократить очередь на выставку
- Как испытать независимого аудитора
- chat-start.md
- monitor.py
- Как подключить свой модуль правил
- PackageTests
- TestAudit
- Document
- Document
- ADR-0005. Границы Core, общая память и обмен данными
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- grok.py
- language_prompt.py
- unavailable
- Источники методик JEBIGA
- TestComposition
- Журнал изменений JEBIGA
- InvalidLanguageCode
- Как проходит интервью
- plan/observations.md

## God Nodes (most connected - your core abstractions)
1. `checked()` - 102 edges
2. `text()` - 76 edges
3. `digest()` - 65 edges
4. `TestReleases` - 58 edges
5. `method()` - 57 edges
6. `profiles()` - 44 edges
7. `proof()` - 42 edges
8. `check_path()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как проверить результаты` --references--> `criteria()`  [INFERRED]
  docs/comparison/README.md → .agents/skills/jebiga/scripts/policy/effectiveness.py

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
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (127 total, 33 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.13
Nodes (3): next_version(), TestReleases, commands()

### Community 1 - "interview.py"
Cohesion: 0.05
Nodes (75): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), active(), attachments(), changed_files() (+67 more)

### Community 2 - "checked"
Cohesion: 0.17
Nodes (25): active_methods(), add_roles(), assign(), assignment_lock(), execute(), extend_task(), language_tag(), legacy_context() (+17 more)

### Community 3 - "knowledge.py"
Cohesion: 0.22
Nodes (23): Заявка и решение, accept(), brief(), exam(), examine(), pending(), process(), run() (+15 more)

### Community 4 - "text"
Cohesion: 0.17
Nodes (21): install(), proposal(), run(), experiment(), check_conditions(), current_files(), day(), guard() (+13 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (36): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+28 more)

### Community 6 - "Registry"
Cohesion: 0.08
Nodes (15): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+7 more)

### Community 7 - "runtime.py"
Cohesion: 0.10
Nodes (38): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA, commands(), discover() (+30 more)

### Community 8 - "publications.py"
Cohesion: 0.13
Nodes (20): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+12 more)

### Community 9 - "__init__.py"
Cohesion: 0.13
Nodes (18): gate(), before_brief(), before_result(), check_team_methods(), prepare_run(), prepare_team(), qualify(), registry() (+10 more)

### Community 10 - "pathlib"
Cohesion: 0.10
Nodes (4): method_report(), reviewed(), build(), snapshot()

### Community 11 - "teams.py"
Cohesion: 0.13
Nodes (18): validate(), build(), assign(), include(), validate(), validate_team(), catalog(), register() (+10 more)

### Community 12 - "profiles"
Cohesion: 0.07
Nodes (30): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+22 more)

### Community 13 - "governance.py"
Cohesion: 0.16
Nodes (27): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+19 more)

### Community 14 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 15 - "json"
Cohesion: 0.13
Nodes (4): handle(), handle(), settings(), add_catalog()

### Community 16 - "re"
Cohesion: 0.16
Nodes (18): Расчёты и поручения, preview(), review_result(), calculation(), number(), calculations(), directive(), document() (+10 more)

### Community 17 - "build_release.py"
Cohesion: 0.16
Nodes (16): claude_entry(), install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent() (+8 more)

### Community 18 - "commands"
Cohesion: 0.21
Nodes (13): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+5 more)

### Community 21 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 22 - "manage_staff"
Cohesion: 0.13
Nodes (22): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+14 more)

### Community 24 - "Roster"
Cohesion: 0.10
Nodes (10): prepare(), method_updates(), alternative(), combinations(), search(), match(), now(), permission() (+2 more)

### Community 26 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 27 - "role_comparison.py"
Cohesion: 0.18
Nodes (9): main(), packages(), render(), briefs(), digest(), main(), observe(), prompt() (+1 more)

### Community 30 - "test_facts.py"
Cohesion: 0.19
Nodes (12): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+4 more)

### Community 31 - "proof"
Cohesion: 0.28
Nodes (12): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+4 more)

### Community 35 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 36 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 40 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 42 - "workspace.py"
Cohesion: 0.11
Nodes (27): Как разобрать карточку из системы управления проектами, Как выбрать кадровую методику, guide(), require_refs(), publish(), dependencies(), sources(), analyse() (+19 more)

### Community 45 - "jebiga.py"
Cohesion: 0.23
Nodes (21): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), install_pack(), installed_entries() (+13 more)

### Community 49 - "page"
Cohesion: 0.22
Nodes (7): page(), proposal(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 50 - "context"
Cohesion: 0.08
Nodes (32): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления (+24 more)

### Community 52 - "Как собрать документы проекта"
Cohesion: 0.16
Nodes (11): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+3 more)

### Community 53 - "digest"
Cohesion: 0.10
Nodes (26): Две области памяти, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, append(), apply(), check() (+18 more)

### Community 54 - "agent_brief"
Cohesion: 0.21
Nodes (22): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+14 more)

### Community 55 - "extensions.md"
Cohesion: 0.08
Nodes (22): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, Если основной чат работает в Claude или Codex, Как выполнить задание (+14 more)

### Community 56 - "README.md"
Cohesion: 0.19
Nodes (10): Как запустить, Как работает платформа, Как скачать, Лицензия, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции (+2 more)

### Community 57 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 58 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 59 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 60 - "qualification.py"
Cohesion: 0.15
Nodes (14): commands(), profiles(), bind(), catalog(), check(), exact(), grant(), link() (+6 more)

### Community 61 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 62 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 63 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 64 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 65 - "Управление проектом"
Cohesion: 0.18
Nodes (11): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка улучшений, Сборка, Согласование, Управление проектом (+3 more)

### Community 66 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 67 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 68 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 69 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 70 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 71 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 72 - "Как команда обновляет методики"
Cohesion: 0.29
Nodes (7): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 73 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 74 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 75 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 76 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 77 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 78 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 79 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 80 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 81 - "revision"
Cohesion: 0.11
Nodes (21): Протокол адаптера, Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, Где нужен протокол, Границы проверки (+13 more)

### Community 82 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 83 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 84 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 87 - "plan.py"
Cohesion: 0.24
Nodes (16): assemble(), chapter(), current(), encode(), graph(), ids(), items(), outline() (+8 more)

### Community 88 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 89 - "CONCEPT.md"
Cohesion: 0.07
Nodes (25): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение, ADR-0011. Сборка команды под задачу, Причина, Проверка (+17 more)

### Community 90 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 91 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 92 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 93 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 94 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 95 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 96 - "method_sources.py"
Cohesion: 0.16
Nodes (10): fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run(), check() (+2 more)

### Community 97 - "decision"
Cohesion: 0.13
Nodes (17): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 4. Передайте результаты исследования, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 1. Опишите задание (+9 more)

### Community 98 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 100 - "describe"
Cohesion: 0.22
Nodes (13): describe(), audit, coordination, engineering, execution, finance, marketing, methodology (+5 more)

### Community 101 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 102 - "compose.py"
Cohesion: 0.24
Nodes (6): listing(), manifest(), run(), source(), read(), catalog()

### Community 103 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 104 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 105 - "ADR-0024. Полномочия и приёмка работ"
Cohesion: 0.50
Nodes (4): ADR-0024. Полномочия и приёмка работ, Последствия, Причина, Решение

### Community 106 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 107 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 110 - "monitor.py"
Cohesion: 0.25
Nodes (3): Как проверить изменение вручную, changes(), excerpt()

### Community 111 - "Как подключить свой модуль правил"
Cohesion: 0.25
Nodes (8): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как проверить актуальность записи, Проверка в отдельном проекте, Управление исполнением, Формат архива

### Community 116 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 117 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 120 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 121 - "Источники методик JEBIGA"
Cohesion: 0.40
Nodes (5): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление

### Community 123 - "Журнал изменений JEBIGA"
Cohesion: 0.50
Nodes (4): 2026-12-21, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 125 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 585 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `Управление проектом`, `decision`, `Разработка JEBIGA`, `question`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `workspace.py`, `monitor.py`, `context`, `Что меняют инструкции специалиста JEBIGA`, `digest`, `extensions.md`, `Работа с JEBIGA`, `Кадровая служба команды`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.13174603174603175 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `knowledge.py`, `text`, `question`, `Registry`, `runtime.py`, `publications.py`, `__init__.py`, `teams.py`, `governance.py`, `re`, `manage_staff`, `Roster`, `proof`, `workspace.py`, `jebiga.py`, `digest`, `agent_brief`, `qualification.py`, `Управление проектом`, `revision`, `plan.py`, `compose.py`, `monitor.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05426356589147287 - nodes in this community are weakly interconnected._
- **Why does `reviewed()` connect `pathlib` to `TestReleases`, `TestService`, `json`, `EmployeeTests`, `TestRuntime`, `TestWorkspace`, `TestBudget`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._