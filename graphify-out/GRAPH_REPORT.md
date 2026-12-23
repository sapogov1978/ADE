# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1159 nodes · 3235 edges · 62 communities (51 shown, 11 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 169 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- jebiga.py
- __init__.py
- interview.py
- TestReleases
- publications.py
- question
- sys
- _api.py
- plan.py
- runtime.py
- TestJEBIGA
- TestRuntime
- project
- Работа с JEBIGA
- json
- README.md
- workspace.py
- EmployeeTests
- TestWorkspace
- profiles
- context
- TestBudget
- TestQualification
- JEBIGA-NNN
- AdapterTests
- ProviderTests
- re
- interface
- TransportTests
- policy-module.md
- Как работает JEBIGA
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как создать и подключить свой адаптер
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- build_release.py
- Сотрудники проекта и назначения в команду
- Как собрать документы проекта
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- ADR-0005. Границы Core, общая память и обмен данными
- Разработка JEBIGA
- JEBIGA-NNN
- Как подключить модель сотруднику
- JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- Независимый аудит проекта
- До переименования
- ADR-0009. Независимый аудит проекта и решение заказчика
- test_audit.py
- Когда подключать модель к JEBIGA
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- adapter_catalog.py
- Как испытать независимого аудитора
- Как подключить свой модуль правил
- Как проверить квалификацию исполнителя
- Справочник подключений JEBIGA
- ADR-0007. Выбор подключения и доступ к ключам API

## God Nodes (most connected - your core abstractions)
1. `checked()` - 72 edges
2. `TestReleases` - 44 edges
3. `profiles()` - 37 edges
4. `main()` - 36 edges
5. `check_path()` - 36 edges
6. `text()` - 33 edges
7. `Ledger` - 25 edges
8. `TestJEBIGA` - 24 edges
9. `Roster` - 23 edges
10. `agent_brief()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  teams/development/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как потребовать согласование перед выдачей задания` --references--> `database()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Как подключить независимый аудит` --references--> `profile()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/runtime.py

## Import Cycles
- None detected.

## Communities (62 total, 11 thin omitted)

### Community 0 - "jebiga.py"
Cohesion: 0.09
Nodes (60): Протокол адаптера, active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts() (+52 more)

### Community 1 - "__init__.py"
Cohesion: 0.08
Nodes (29): load(), Directory, before_brief(), before_result(), check_team_methods(), latest_methods(), manage_budget(), manage_staff() (+21 more)

### Community 2 - "interview.py"
Cohesion: 0.08
Nodes (51): required(), core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., Выделите время и назначьте проверку, Подготовьте документ (+43 more)

### Community 3 - "TestReleases"
Cohesion: 0.10
Nodes (5): TestAudit, TestPublications, next_version(), TestReleases, commands()

### Community 4 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 5 - "question"
Cohesion: 0.10
Nodes (30): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+22 more)

### Community 6 - "sys"
Cohesion: 0.14
Nodes (3): add_catalog(), build(), snapshot()

### Community 7 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 8 - "plan.py"
Cohesion: 0.06
Nodes (55): check_report(), commands(), current(), decide(), finish(), gate(), materials(), prepare() (+47 more)

### Community 9 - "runtime.py"
Cohesion: 0.16
Nodes (19): blocked(), describe(), discover(), dispatch(), invoke(), manage(), now(), output() (+11 more)

### Community 11 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 12 - "project"
Cohesion: 0.25
Nodes (7): Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение, project(), Общие данные, Память, граф и сообщения

### Community 13 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 14 - "json"
Cohesion: 0.21
Nodes (5): handle(), api(), handle(), handle(), settings()

### Community 15 - "README.md"
Cohesion: 0.20
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 16 - "workspace.py"
Cohesion: 0.23
Nodes (15): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+7 more)

### Community 19 - "profiles"
Cohesion: 0.06
Nodes (37): profiles(), catalog(), state_transitions, stock_reservation, jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist (+29 more)

### Community 20 - "context"
Cohesion: 0.14
Nodes (18): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, context(), JEBIGA Core 0.16.2, Выпуски ролей (+10 more)

### Community 23 - "JEBIGA-NNN"
Cohesion: 0.11
Nodes (17): JEBIGA-NNN, Документы проекта, Допуски к заданиям, Интервью и решения пользователя, Исследования и корректировки, Исходный запрос, Итог, Команда (+9 more)

### Community 26 - "re"
Cohesion: 0.28
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 27 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 30 - "policy-module.md"
Cohesion: 0.15
Nodes (10): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение, Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план (+2 more)

### Community 31 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда разработки (+5 more)

### Community 33 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 34 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 35 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 36 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 37 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 38 - "build_release.py"
Cohesion: 0.22
Nodes (9): install(), module_payload(), payload(), archive(), build_agent(), build_catalog(), build_core(), build_module() (+1 more)

### Community 39 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 40 - "Как собрать документы проекта"
Cohesion: 0.25
Nodes (8): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор

### Community 41 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 42 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 43 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 44 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 45 - "Разработка JEBIGA"
Cohesion: 0.29
Nodes (7): Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 46 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 47 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 48 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 49 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 50 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 51 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 52 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 54 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

### Community 55 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 56 - "adapter_catalog.py"
Cohesion: 0.27
Nodes (9): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands() (+1 more)

### Community 57 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 58 - "Как подключить свой модуль правил"
Cohesion: 0.29
Nodes (7): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Проверка в отдельном проекте, Формат архива

### Community 59 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 60 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 61 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

## Knowledge Gaps
- **29 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 345 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `jebiga.py`, `__init__.py`, `Как создать и подключить свой адаптер`, `Кадровая служба команды`, `publications.py`, `plan.py`, `project`, `JEBIGA`, `До переименования`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `checked()` (e.g. with `Проверьте утверждение` and `Черновик`) actually correct?**
  _`checked()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08857808857808858 - nodes in this community are weakly interconnected._
- **Why does `Проверка полноты интервью по предметным областям` connect `question` to `usage.md`, `interview.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07868852459016394 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `interview.py` to `question`, `json`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._