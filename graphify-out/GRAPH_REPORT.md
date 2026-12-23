# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1410 nodes · 3922 edges · 87 communities (67 shown, 20 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 183 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interview.py
- jebiga.py
- TestReleases
- question
- runtime.py
- publications.py
- __init__.py
- _api.py
- JEBIGA
- method
- text
- qualification.py
- TestJEBIGA
- TestRuntime
- profiles
- teams.py
- method_sources.py
- EmployeeTests
- TestWorkspace
- workspace.py
- Работа с JEBIGA
- TestBudget
- TestQualification
- agent_brief
- json
- ManagementTests
- AdapterTests
- team_catalog
- TestPublications
- interview_benchmark.py
- ProviderTests
- interface
- TransportTests
- TestBuildRelease
- ollama.py
- README.md
- connections.py
- Как работает JEBIGA
- adapter_catalog.py
- project
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- context
- main
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- sys
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Разработка JEBIGA
- Как проверить универсальность решения JEBIGA
- Управление проектом
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- Как проверить квалификацию исполнителя
- current_catalog
- ADR-0001. Независимость JEBIGA Core от состава команды
- Независимый аудит проекта
- До переименования
- ADR-0007. Выбор подключения и доступ к ключам API
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- Когда подключать модель к JEBIGA
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- analyst.md
- Как команда управляет проектом
- Как испытать независимого аудитора
- Как подключить свой модуль правил
- install.py
- language_prompt.py
- Модуль управления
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
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Запуск через адаптер` --references--> `agent_brief()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/jebiga.py

## Import Cycles
- None detected.

## Communities (87 total, 20 thin omitted)

### Community 0 - "interview.py"
Cohesion: 0.06
Nodes (68): required(), attachments(), changed_files(), citation(), classify(), evidence(), field(), inline() (+60 more)

### Community 1 - "jebiga.py"
Cohesion: 0.21
Nodes (28): active_methods(), add_roles(), assign(), extend_task(), index(), install_pack(), installed_entries(), latest_version() (+20 more)

### Community 2 - "TestReleases"
Cohesion: 0.10
Nodes (5): TestAudit, TestComposition, next_version(), TestReleases, commands()

### Community 3 - "question"
Cohesion: 0.06
Nodes (49): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+41 more)

### Community 4 - "runtime.py"
Cohesion: 0.17
Nodes (20): 4. Проверьте изменения, Как подключить Ollama или Codex CLI, blocked(), describe(), discover(), dispatch(), manage(), now() (+12 more)

### Community 5 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 6 - "__init__.py"
Cohesion: 0.06
Nodes (37): commands(), load(), commands(), commands(), commands(), Directory, commands(), before_brief() (+29 more)

### Community 7 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 8 - "JEBIGA"
Cohesion: 0.40
Nodes (5): JEBIGA, Выбор команды, Выбор подключения, Первый вопрос и язык заказчика, Свой адаптер

### Community 9 - "method"
Cohesion: 0.06
Nodes (50): validate(), build(), assign(), include(), describe(), listing(), manifest(), read() (+42 more)

### Community 10 - "text"
Cohesion: 0.07
Nodes (59): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+51 more)

### Community 14 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 15 - "profiles"
Cohesion: 0.07
Nodes (27): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+19 more)

### Community 16 - "teams.py"
Cohesion: 0.20
Nodes (11): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_components(), build_core(), build_module() (+3 more)

### Community 17 - "method_sources.py"
Cohesion: 0.11
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 20 - "workspace.py"
Cohesion: 0.23
Nodes (17): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+9 more)

### Community 21 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 24 - "agent_brief"
Cohesion: 0.21
Nodes (22): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+14 more)

### Community 25 - "json"
Cohesion: 0.18
Nodes (4): handle(), invoke(), handle(), settings()

### Community 28 - "team_catalog"
Cohesion: 0.17
Nodes (13): Протокол адаптера, git(), read_profile(), team_catalog(), local(), read(), register(), run() (+5 more)

### Community 30 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 32 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 38 - "README.md"
Cohesion: 0.20
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 39 - "connections.py"
Cohesion: 0.29
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 40 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 41 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 42 - "project"
Cohesion: 0.14
Nodes (13): Установка, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение, project(), ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка (+5 more)

### Community 43 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 44 - "context"
Cohesion: 0.13
Nodes (19): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA Core 0.17.1, Выпуски ролей, Модуль управления (+11 more)

### Community 45 - "main"
Cohesion: 0.20
Nodes (10): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), legacy_context(), main(), project_language(), set_language() (+2 more)

### Community 46 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 47 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 48 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 49 - "sys"
Cohesion: 0.21
Nodes (3): add_catalog(), build(), snapshot()

### Community 50 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание

### Community 51 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 52 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 53 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 54 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 55 - "Управление проектом"
Cohesion: 0.29
Nodes (7): Выбор подхода, Исполнение, Как добавить методологию, Проверка улучшений, Сборка, Согласование, Управление проектом

### Community 56 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 57 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 58 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 59 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 60 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 61 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 62 - "Как проверить квалификацию исполнителя"
Cohesion: 0.18
Nodes (10): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, Испытание и допуск, Как проверить квалификацию исполнителя, Как выполнить задание, Как узнать, что доступно, Когда нужен ключ API (+2 more)

### Community 63 - "current_catalog"
Cohesion: 0.24
Nodes (11): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), install_team(), register_team() (+3 more)

### Community 64 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 66 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 67 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 68 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 69 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 70 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 71 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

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

### Community 78 - "analyst.md"
Cohesion: 0.50
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 79 - "Как команда управляет проектом"
Cohesion: 0.50
Nodes (4): Как команда управляет проектом, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 80 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 81 - "Как подключить свой модуль правил"
Cohesion: 0.33
Nodes (6): Интерфейс 1, Как подключить документы, Как подключить свой модуль правил, Проверка в отдельном проекте, Управление исполнением, Формат архива

### Community 82 - "install.py"
Cohesion: 0.47
Nodes (3): install(), module_payload(), payload()

### Community 84 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 423 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `jebiga.py` to `question`, `runtime.py`, `publications.py`, `__init__.py`, `connections.py`, `adapter_catalog.py`, `text`, `method`, `qualification.py`, `main`, `teams.py`, `workspace.py`, `Управление проектом`, `agent_brief`, `team_catalog`, `current_catalog`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.059018367961457395 - nodes in this community are weakly interconnected._
- **Why does `TestJEBIGA` connect `TestJEBIGA` to `sys`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.09571655208884189 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `json`, `question`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._