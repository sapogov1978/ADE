# Graph Report - JEBIGA  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 894 nodes · 2410 edges · 46 communities (35 shown, 11 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 119 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- __init__.py
- jebiga.py
- teams.py
- sys
- TestReleases
- _api.py
- profiles
- interview.py
- runtime.py
- TestJEBIGA
- TestRuntime
- TestInterview
- json
- workspace.py
- EmployeeTests
- TestWorkspace
- connections.py
- TestBudget
- TestQualification
- adapter_catalog.py
- AdapterTests
- ProviderTests
- interface
- CHANGELOG.md
- TransportTests
- Работа с JEBIGA
- context
- Среды исполнения и модели
- Как работает JEBIGA
- JEBIGA-NNN
- Бюджет проекта
- JEBIGA Core 0.14.0
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- message
- ADR-0005. Границы Core, общая память и обмен данными
- JEBIGA-NNN
- Как проверить квалификацию исполнителя
- ollama.py
- codex.py

## God Nodes (most connected - your core abstractions)
1. `checked()` - 61 edges
2. `profiles()` - 36 edges
3. `TestReleases` - 35 edges
4. `check_path()` - 34 edges
5. `main()` - 31 edges
6. `Ledger` - 25 edges
7. `Roster` - 23 edges
8. `TestJEBIGA` - 23 edges
9. `agent_brief()` - 22 edges
10. `new_task()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Подключение готовой команды` --references--> `context()`  [INFERRED]
  docs/core.md → .agents/skills/jebiga/scripts/policy/__init__.py
- `Предыдущие установки` --references--> `context()`  [INFERRED]
  docs/core.md → .agents/skills/jebiga/scripts/policy/__init__.py
- `Продолжение задачи` --references--> `context()`  [INFERRED]
  docs/core.md → .agents/skills/jebiga/scripts/policy/__init__.py
- `Как читать прежние задачи` --references--> `context()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/policy/__init__.py

## Import Cycles
- None detected.

## Communities (46 total, 11 thin omitted)

### Community 0 - "__init__.py"
Cohesion: 0.07
Nodes (30): Directory, before_brief(), before_result(), check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates() (+22 more)

### Community 1 - "jebiga.py"
Cohesion: 0.12
Nodes (54): Как написать свой адаптер, active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts() (+46 more)

### Community 2 - "teams.py"
Cohesion: 0.06
Nodes (31): amount(), commands(), display(), forecast(), Ledger, quantities(), commands(), commands() (+23 more)

### Community 3 - "sys"
Cohesion: 0.13
Nodes (3): add_catalog(), build(), snapshot()

### Community 5 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 6 - "profiles"
Cohesion: 0.07
Nodes (34): profiles(), state_transitions, stock_reservation, jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer (+26 more)

### Community 7 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 8 - "runtime.py"
Cohesion: 0.25
Nodes (10): describe(), dispatch(), invoke(), now(), output(), receipt(), receipt_path(), save() (+2 more)

### Community 10 - "TestRuntime"
Cohesion: 0.31
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 11 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью JEBIGA, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 12 - "json"
Cohesion: 0.20
Nodes (10): install(), module_payload(), payload(), archive(), build_adapter(), build_agent(), build_catalog(), build_core() (+2 more)

### Community 13 - "workspace.py"
Cohesion: 0.22
Nodes (13): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+5 more)

### Community 16 - "connections.py"
Cohesion: 0.19
Nodes (20): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+12 more)

### Community 19 - "adapter_catalog.py"
Cohesion: 0.33
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 22 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 23 - "CHANGELOG.md"
Cohesion: 0.09
Nodes (34): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания, ADR-0001. Независимость JEBIGA Core от состава команды (+26 more)

### Community 25 - "Работа с JEBIGA"
Cohesion: 0.12
Nodes (17): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как перенести расширения (+9 more)

### Community 26 - "context"
Cohesion: 0.16
Nodes (15): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения (+7 more)

### Community 27 - "Среды исполнения и модели"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как настроить Grok для сотрудника, Как подключить среду, Как узнать, что доступно, Когда нужен ключ API, Среды исполнения и модели

### Community 28 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда разработки (+5 more)

### Community 29 - "JEBIGA-NNN"
Cohesion: 0.15
Nodes (12): JEBIGA-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 30 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 31 - "JEBIGA Core 0.14.0"
Cohesion: 0.18
Nodes (11): JEBIGA Core 0.14.0, Выпуски ролей, Модуль управления, Подключение готовой команды, Предыдущие установки, Продолжение задачи, Свои агенты и экспертизы, Сотрудники проекта (+3 more)

### Community 32 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 33 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 34 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 35 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 36 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 37 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 38 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 39 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 40 - "message"
Cohesion: 0.29
Nodes (7): message(), positive(), 2026-12-21, 2026-12-22, До переименования, Журнал изменений JEBIGA, Память, граф и сообщения

### Community 41 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 42 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 43 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

## Knowledge Gaps
- **29 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 269 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `__init__.py`, `jebiga.py`, `teams.py`, `Кадровая служба команды`, `Как создать и подключить свой адаптер`, `message`, `Работа с JEBIGA`, `JEBIGA Core 0.14.0`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 28 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07244843997884717 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11904761904761904 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `jebiga.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._