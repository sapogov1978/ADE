# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1200 nodes · 3359 edges · 69 communities (55 shown, 14 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 169 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Registry
- jebiga.py
- __init__.py
- TestReleases
- interview.py
- template
- publications.py
- question
- subprocess
- _api.py
- runtime.py
- connections.py
- TestJEBIGA
- TestRuntime
- json
- workspace.py
- EmployeeTests
- TestWorkspace
- TestBudget
- TestQualification
- AdapterTests
- TestPublications
- ProviderTests
- interface
- TestBuildRelease
- re
- ollama.py
- TransportTests
- Работа с JEBIGA
- context
- plan.py
- README.md
- audit.py
- qualification.py
- Как работает JEBIGA
- profiles
- message
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- problem
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Team
- Как подключить свой модуль правил
- JEBIGA-NNN
- Как подключить модель сотруднику
- Как проверить квалификацию исполнителя
- Справочник подключений JEBIGA
- JEBIGA
- Как собрать команду под задачу
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0005. Границы Core, общая память и обмен данными
- Независимый аудит проекта
- До переименования
- ADR-0007. Выбор подключения и доступ к ключам API
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- plan/README.md
- Когда подключать модель к JEBIGA
- Как испытать независимого аудитора

## God Nodes (most connected - your core abstractions)
1. `checked()` - 74 edges
2. `TestReleases` - 47 edges
3. `profiles()` - 37 edges
4. `main()` - 36 edges
5. `check_path()` - 36 edges
6. `text()` - 33 edges
7. `Ledger` - 25 edges
8. `TestJEBIGA` - 24 edges
9. `Roster` - 23 edges
10. `agent_brief()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  components/interview/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Как подключить независимый аудит` --references--> `profile()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/runtime.py
- `Как потребовать согласование перед выдачей задания` --references--> `database()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py

## Import Cycles
- None detected.

## Communities (69 total, 14 thin omitted)

### Community 0 - "Registry"
Cohesion: 0.20
Nodes (3): Registry, Requirements, visit()

### Community 1 - "jebiga.py"
Cohesion: 0.08
Nodes (69): Протокол адаптера, active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts() (+61 more)

### Community 2 - "__init__.py"
Cohesion: 0.08
Nodes (28): load(), before_brief(), before_result(), check_team_methods(), latest_methods(), manage_budget(), manage_staff(), candidate() (+20 more)

### Community 3 - "TestReleases"
Cohesion: 0.10
Nodes (5): TestAudit, TestComposition, next_version(), TestReleases, commands()

### Community 4 - "interview.py"
Cohesion: 0.08
Nodes (51): required(), Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, attachments(), changed_files() (+43 more)

### Community 5 - "template"
Cohesion: 0.11
Nodes (20): validate(), build(), assign(), include(), listing(), manifest(), run(), source() (+12 more)

### Community 6 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 7 - "question"
Cohesion: 0.10
Nodes (30): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+22 more)

### Community 8 - "subprocess"
Cohesion: 0.13
Nodes (3): add_catalog(), build(), snapshot()

### Community 9 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 10 - "runtime.py"
Cohesion: 0.17
Nodes (20): commands(), blocked(), commands(), describe(), discover(), dispatch(), invoke(), manage() (+12 more)

### Community 11 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 13 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 14 - "json"
Cohesion: 0.17
Nodes (4): handle(), handle(), settings(), TestAuditRules

### Community 15 - "workspace.py"
Cohesion: 0.24
Nodes (13): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+5 more)

### Community 23 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 25 - "re"
Cohesion: 0.13
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 28 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 29 - "context"
Cohesion: 0.11
Nodes (21): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Модуль управления, context() (+13 more)

### Community 30 - "plan.py"
Cohesion: 0.30
Nodes (16): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+8 more)

### Community 31 - "README.md"
Cohesion: 0.20
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 34 - "audit.py"
Cohesion: 0.27
Nodes (12): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+4 more)

### Community 35 - "qualification.py"
Cohesion: 0.12
Nodes (13): commands(), commands(), commands(), commands(), Directory, commands(), commands(), commands() (+5 more)

### Community 36 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+5 more)

### Community 37 - "profiles"
Cohesion: 0.06
Nodes (42): profiles(), describe(), audit, coordination, engineering, interview, fact_checking, requirements_interview (+34 more)

### Community 38 - "message"
Cohesion: 0.24
Nodes (9): Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение, project(), message(), positive(), Общие данные (+1 more)

### Community 39 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 40 - "problem"
Cohesion: 0.25
Nodes (9): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+1 more)

### Community 41 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 42 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 43 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 44 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 45 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 46 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 47 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 48 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 50 - "Как подключить свой модуль правил"
Cohesion: 0.29
Nodes (7): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Проверка в отдельном проекте, Формат архива

### Community 51 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 52 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 53 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 54 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 55 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 56 - "Как собрать команду под задачу"
Cohesion: 0.33
Nodes (6): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 57 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 58 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 59 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 60 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 61 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 62 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 63 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 64 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 65 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 66 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 67 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

### Community 68 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **32 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+27 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 355 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `jebiga.py` to `__init__.py`, `audit.py`, `qualification.py`, `template`, `publications.py`, `interview.py`, `problem`, `question`, `runtime.py`, `connections.py`, `workspace.py`, `re`, `plan.py`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `checked()` (e.g. with `Проверьте утверждение` and `Черновик`) actually correct?**
  _`checked()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _32 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0774526678141136 - nodes in this community are weakly interconnected._
- **Why does `revision()` connect `jebiga.py` to `Независимый аудит проекта`, `Работа с JEBIGA`, `question`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08065458796025717 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `interview.py` to `json`, `question`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._