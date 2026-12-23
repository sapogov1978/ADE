# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1424 nodes · 3945 edges · 89 communities (73 shown, 16 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 184 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- jebiga.py
- TestReleases
- question
- sys
- publications.py
- Roster
- _api.py
- __init__.py
- teams.py
- interview.py
- Registry
- qualification.py
- connections.py
- runtime.py
- TestJEBIGA
- TestRuntime
- text
- Работа с JEBIGA
- governance.py
- EmployeeTests
- TestWorkspace
- workspace.py
- README.md
- TestBudget
- TestQualification
- context
- extensions.md
- ManagementTests
- json
- AdapterTests
- audit.py
- Как работает JEBIGA
- TestPublications
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- Как подключить свой модуль правил
- TransportTests
- method
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как создать и подключить свой адаптер
- problem
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- project
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Разработка JEBIGA
- Как проверить универсальность решения JEBIGA
- Управление проектом
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- JEBIGA-NNN
- Как подключить модель сотруднику
- Как проверить квалификацию исполнителя
- profiles
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0005. Границы Core, общая память и обмен данными
- Независимый аудит проекта
- JEBIGA
- До переименования
- method_sources.py
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- Как команда управляет проектом
- Модуль управления
- checked
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Как проходит интервью
- plan/README.md
- Как испытать независимого аудитора
- agent_brief
- build_release.py
- main
- team_catalog
- language_prompt.py
- Team
- TestAuditRules

## God Nodes (most connected - your core abstractions)
1. `checked()` - 80 edges
2. `TestReleases` - 49 edges
3. `text()` - 41 edges
4. `profiles()` - 39 edges
5. `check_path()` - 37 edges
6. `agent_brief()` - 36 edges
7. `main()` - 36 edges
8. `read_profile()` - 27 edges
9. `digest()` - 26 edges
10. `context()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  components/interview/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Как подключить независимый аудит` --references--> `profile()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/runtime.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py

## Import Cycles
- None detected.

## Communities (89 total, 16 thin omitted)

### Community 0 - "jebiga.py"
Cohesion: 0.17
Nodes (22): add_roles(), catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), git(), include_extensions() (+14 more)

### Community 1 - "TestReleases"
Cohesion: 0.10
Nodes (5): TestAudit, TestComposition, next_version(), TestReleases, commands()

### Community 2 - "question"
Cohesion: 0.08
Nodes (35): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+27 more)

### Community 3 - "sys"
Cohesion: 0.10
Nodes (3): add_catalog(), build(), snapshot()

### Community 4 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 5 - "Roster"
Cohesion: 0.13
Nodes (11): check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), commands(), now() (+3 more)

### Community 6 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 7 - "__init__.py"
Cohesion: 0.14
Nodes (17): load(), Directory, before_brief(), before_result(), manage_budget(), prepare_run(), qualify(), registry() (+9 more)

### Community 8 - "teams.py"
Cohesion: 0.10
Nodes (21): validate(), build(), assign(), include(), listing(), manifest(), run(), source() (+13 more)

### Community 9 - "interview.py"
Cohesion: 0.05
Nodes (73): required(), Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, attachments(), changed_files() (+65 more)

### Community 10 - "Registry"
Cohesion: 0.18
Nodes (3): Registry, failures(), Requirements

### Community 11 - "qualification.py"
Cohesion: 0.15
Nodes (8): commands(), commands(), commands(), commands(), commands(), commands(), commands(), commands()

### Community 12 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 13 - "runtime.py"
Cohesion: 0.17
Nodes (20): commands(), blocked(), commands(), describe(), discover(), dispatch(), invoke(), manage() (+12 more)

### Community 15 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 16 - "text"
Cohesion: 0.22
Nodes (20): experiment(), assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+12 more)

### Community 17 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 18 - "governance.py"
Cohesion: 0.18
Nodes (25): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+17 more)

### Community 21 - "workspace.py"
Cohesion: 0.23
Nodes (16): analyse(), commands(), database(), entry(), graph(), identifier(), latest(), memory() (+8 more)

### Community 22 - "README.md"
Cohesion: 0.26
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 26 - "context"
Cohesion: 0.14
Nodes (18): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA Core 0.17.1, Выпуски ролей, Модуль управления (+10 more)

### Community 27 - "extensions.md"
Cohesion: 0.17
Nodes (9): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+1 more)

### Community 29 - "json"
Cohesion: 0.24
Nodes (5): handle(), api(), handle(), handle(), settings()

### Community 31 - "audit.py"
Cohesion: 0.28
Nodes (12): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+4 more)

### Community 32 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 34 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 36 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 38 - "Как подключить свой модуль правил"
Cohesion: 0.29
Nodes (7): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Проверка в отдельном проекте, Управление исполнением, Формат архива

### Community 40 - "method"
Cohesion: 0.11
Nodes (32): describe(), method(), audit, coordination, engineering, execution, leadership, management_methods (+24 more)

### Community 41 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 42 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 43 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание

### Community 44 - "problem"
Cohesion: 0.25
Nodes (9): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+1 more)

### Community 45 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 46 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 47 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 48 - "project"
Cohesion: 0.14
Nodes (13): Установка, Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA, Две области памяти (+5 more)

### Community 49 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 50 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 51 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 52 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 53 - "Управление проектом"
Cohesion: 0.29
Nodes (7): Выбор подхода, Исполнение, Как добавить методологию, Проверка улучшений, Сборка, Согласование, Управление проектом

### Community 54 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 55 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 56 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 57 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 58 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 59 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 60 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 61 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 62 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 63 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 64 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 65 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 66 - "method_sources.py"
Cohesion: 0.11
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 67 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 68 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 69 - "Как команда управляет проектом"
Cohesion: 0.40
Nodes (5): Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 70 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 71 - "checked"
Cohesion: 0.24
Nodes (20): active_methods(), assign(), extend_task(), install_pack(), installed_entries(), latest_version(), legacy_context(), load_policy() (+12 more)

### Community 72 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 73 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 74 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 75 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 76 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 77 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 78 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 79 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 81 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 82 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 83 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 84 - "main"
Cohesion: 0.23
Nodes (11): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), participants(), project_language(), set_language() (+3 more)

### Community 85 - "team_catalog"
Cohesion: 0.32
Nodes (7): Протокол адаптера, team_catalog(), local(), read(), register(), from_folder(), delivery()

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 432 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `jebiga.py`, `question`, `publications.py`, `Roster`, `__init__.py`, `teams.py`, `interview.py`, `qualification.py`, `connections.py`, `runtime.py`, `text`, `governance.py`, `workspace.py`, `audit.py`, `problem`, `Управление проектом`, `agent_brief`, `main`, `team_catalog`?**
  _High betweenness centrality (0.121) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.09571655208884189 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `question`, `sys`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.07719298245614035 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `jebiga.py`, `method`, `agent_brief`, `checked`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._