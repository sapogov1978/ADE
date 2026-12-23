# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1294 nodes · 3587 edges · 80 communities (66 shown, 14 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 180 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interview.py
- jebiga.py
- __init__.py
- TestReleases
- question
- publications.py
- sys
- _api.py
- Registry
- connections.py
- runtime.py
- TestJEBIGA
- TestRuntime
- json
- plan.py
- template
- teams.py
- EmployeeTests
- TestWorkspace
- describe
- workspace.py
- audit.py
- commands
- TestBudget
- TestQualification
- AdapterTests
- TestPublications
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- Как подключить свой модуль правил
- TransportTests
- Работа с JEBIGA
- README.md
- context
- project
- usage.md
- Как работает JEBIGA
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- problem
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Разработка JEBIGA
- Как проверить универсальность решения JEBIGA
- Как создать и подключить свой адаптер
- Работа с репозиторием JEBIGA
- ADR-0005. Границы Core, общая память и обмен данными
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- Как проверить квалификацию исполнителя
- JEBIGA
- Как собрать команду под задачу
- ADR-0001. Независимость JEBIGA Core от состава команды
- Как аналитик выбирает следующий вопрос
- Независимый аудит проекта
- До переименования
- ADR-0007. Выбор подключения и доступ к ключам API
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- profiles
- read_profile
- method_sources.py
- checked
- agent_brief
- fact_checks.py
- re
- install_pack
- Справочник подключений JEBIGA
- language_prompt.py
- Team
- Когда подключать модель к JEBIGA
- InvalidLanguageCode

## God Nodes (most connected - your core abstractions)
1. `checked()` - 75 edges
2. `TestReleases` - 48 edges
3. `profiles()` - 37 edges
4. `check_path()` - 37 edges
5. `main()` - 36 edges
6. `agent_brief()` - 35 edges
7. `text()` - 33 edges
8. `read_profile()` - 27 edges
9. `Ledger` - 25 edges
10. `question()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  components/interview/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Как подключить независимый аудит` --references--> `profile()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/runtime.py
- `Запуск через адаптер` --references--> `agent_brief()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/jebiga.py

## Import Cycles
- None detected.

## Communities (80 total, 14 thin omitted)

### Community 0 - "interview.py"
Cohesion: 0.19
Nodes (21): required(), classify(), field(), add_areas(), affected(), amend(), apply(), assess() (+13 more)

### Community 1 - "jebiga.py"
Cohesion: 0.19
Nodes (25): catalog(), current_catalog(), describe(), extend_task(), extension_catalog(), git(), include_extensions(), index() (+17 more)

### Community 2 - "__init__.py"
Cohesion: 0.08
Nodes (29): load(), Directory, before_brief(), before_result(), check_team_methods(), latest_methods(), manage_budget(), manage_staff() (+21 more)

### Community 3 - "TestReleases"
Cohesion: 0.10
Nodes (5): TestAudit, TestComposition, next_version(), TestReleases, commands()

### Community 4 - "question"
Cohesion: 0.07
Nodes (39): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью (+31 more)

### Community 5 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 6 - "sys"
Cohesion: 0.11
Nodes (3): add_catalog(), build(), snapshot()

### Community 7 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 8 - "Registry"
Cohesion: 0.18
Nodes (3): Registry, Requirements, visit()

### Community 9 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 10 - "runtime.py"
Cohesion: 0.17
Nodes (20): commands(), blocked(), commands(), describe(), discover(), dispatch(), invoke(), manage() (+12 more)

### Community 12 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 13 - "json"
Cohesion: 0.19
Nodes (4): handle(), handle(), settings(), TestAuditRules

### Community 14 - "plan.py"
Cohesion: 0.30
Nodes (16): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+8 more)

### Community 15 - "template"
Cohesion: 0.11
Nodes (20): validate(), build(), assign(), include(), listing(), manifest(), run(), source() (+12 more)

### Community 16 - "teams.py"
Cohesion: 0.13
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 19 - "describe"
Cohesion: 0.43
Nodes (7): describe(), audit, coordination, engineering, planning, qualification, jebiga_project_auditor

### Community 20 - "workspace.py"
Cohesion: 0.23
Nodes (15): analyse(), commands(), database(), entry(), graph(), identifier(), latest(), memory() (+7 more)

### Community 21 - "audit.py"
Cohesion: 0.18
Nodes (16): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+8 more)

### Community 22 - "commands"
Cohesion: 0.25
Nodes (8): commands(), commands(), commands(), commands(), commands(), commands(), commands(), commands()

### Community 27 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 29 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 31 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (8): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Проверка в отдельном проекте, Формат архива

### Community 33 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 34 - "README.md"
Cohesion: 0.20
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 35 - "context"
Cohesion: 0.11
Nodes (21): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Модуль управления, context() (+13 more)

### Community 37 - "project"
Cohesion: 0.25
Nodes (7): Установка, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение, project(), Память, граф и сообщения

### Community 38 - "usage.md"
Cohesion: 0.33
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 39 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+5 more)

### Community 40 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 41 - "problem"
Cohesion: 0.25
Nodes (9): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+1 more)

### Community 42 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 43 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 44 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 45 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 46 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 47 - "Разработка JEBIGA"
Cohesion: 0.17
Nodes (12): local(), register(), from_folder(), Испытания аналитика, Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git (+4 more)

### Community 48 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 49 - "Как создать и подключить свой адаптер"
Cohesion: 0.22
Nodes (9): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+1 more)

### Community 50 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 51 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 52 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 53 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 54 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 55 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 56 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 57 - "Как собрать команду под задачу"
Cohesion: 0.33
Nodes (6): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 58 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 59 - "Как аналитик выбирает следующий вопрос"
Cohesion: 0.33
Nodes (6): Как аналитик выбирает следующий вопрос, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Профили интервью

### Community 60 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 61 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 62 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 63 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 64 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 65 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 66 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 67 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 68 - "read_profile"
Cohesion: 0.09
Nodes (26): encode(), method(), method_file(), profile_catalog(), read_profile(), references(), run(), used_methods() (+18 more)

### Community 69 - "method_sources.py"
Cohesion: 0.11
Nodes (10): Document, fetch(), fingerprint(), main(), NoRedirect, report(), run(), check() (+2 more)

### Community 70 - "checked"
Cohesion: 0.20
Nodes (21): active_methods(), add_roles(), assign(), assignment_lock(), execute(), language_tag(), legacy_context(), load_policy() (+13 more)

### Community 71 - "agent_brief"
Cohesion: 0.24
Nodes (20): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+12 more)

### Community 72 - "fact_checks.py"
Cohesion: 0.20
Nodes (12): attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest(), plain() (+4 more)

### Community 73 - "re"
Cohesion: 0.32
Nodes (10): main(), refresh(), catalog(), check(), focus_keys(), known(), read(), recommend() (+2 more)

### Community 74 - "install_pack"
Cohesion: 0.39
Nodes (7): check_conflicts(), install_pack(), installed_entries(), project_extensions(), read_pack(), unique_fields(), version_key()

### Community 75 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 78 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 392 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `method()` connect `read_profile` to `interview.py`, `question`, `checked`, `fact_checks.py`, `re`, `json`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Проверьте утверждение` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07826546800634585 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `jebiga.py`, `__init__.py`, `question`, `publications.py`, `agent_brief`, `connections.py`, `install_pack`, `problem`, `runtime.py`, `plan.py`, `template`, `teams.py`, `Как создать и подключить свой адаптер`, `workspace.py`, `audit.py`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.09726775956284153 - nodes in this community are weakly interconnected._
- **Why does `Проверка полноты интервью по предметным областям` connect `question` to `read_profile`, `usage.md`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._