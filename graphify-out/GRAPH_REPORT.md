# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 909 nodes · 2462 edges · 45 communities (34 shown, 11 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 122 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- teams.py
- jebiga.py
- __init__.py
- runtime.py
- TestReleases
- sys
- interview.py
- TestRuntime
- TestJEBIGA
- TestInterview
- workspace.py
- EmployeeTests
- TestWorkspace
- _api.py
- json
- TestBudget
- TestQualification
- CHANGELOG.md
- AdapterTests
- ProviderTests
- interface
- ollama.py
- context
- TransportTests
- Работа с JEBIGA
- connections.py
- Как работает JEBIGA
- JEBIGA-NNN
- adapter_catalog.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- profiles
- Как создать и подключить свой адаптер
- Бюджет проекта
- Как проверить квалификацию исполнителя
- Как проверить универсальность решения JEBIGA
- ADR-0005. Границы Core, общая память и обмен данными
- Разработка JEBIGA
- JEBIGA-NNN
- JEBIGA
- До переименования
- Как передать результат
- Среды исполнения и модели
- codex.py

## God Nodes (most connected - your core abstractions)
1. `checked()` - 62 edges
2. `TestReleases` - 36 edges
3. `profiles()` - 36 edges
4. `check_path()` - 35 edges
5. `main()` - 34 edges
6. `Ledger` - 25 edges
7. `Roster` - 23 edges
8. `TestJEBIGA` - 23 edges
9. `context()` - 23 edges
10. `agent_brief()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Как читать прежние задачи` --references--> `context()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/policy/__init__.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Запуск через адаптер` --references--> `agent_brief()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/jebiga.py

## Import Cycles
- None detected.

## Communities (45 total, 11 thin omitted)

### Community 0 - "teams.py"
Cohesion: 0.06
Nodes (30): amount(), commands(), display(), forecast(), Ledger, quantities(), commands(), commands() (+22 more)

### Community 1 - "jebiga.py"
Cohesion: 0.11
Nodes (58): Как написать свой адаптер, active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts() (+50 more)

### Community 2 - "__init__.py"
Cohesion: 0.07
Nodes (31): Directory, before_brief(), before_result(), check_team_methods(), latest_methods(), manage_budget(), manage_staff(), candidate() (+23 more)

### Community 3 - "runtime.py"
Cohesion: 0.25
Nodes (10): describe(), dispatch(), invoke(), now(), output(), receipt(), receipt_path(), save() (+2 more)

### Community 5 - "sys"
Cohesion: 0.13
Nodes (3): add_catalog(), build(), snapshot()

### Community 6 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 7 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 9 - "TestInterview"
Cohesion: 0.18
Nodes (13): Запись, Интервью JEBIGA, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 10 - "workspace.py"
Cohesion: 0.20
Nodes (16): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+8 more)

### Community 13 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 14 - "json"
Cohesion: 0.20
Nodes (10): install(), module_payload(), payload(), archive(), build_adapter(), build_agent(), build_catalog(), build_core() (+2 more)

### Community 17 - "CHANGELOG.md"
Cohesion: 0.09
Nodes (35): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду (+27 more)

### Community 20 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 22 - "context"
Cohesion: 0.14
Nodes (18): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, context(), JEBIGA Core 0.15.0, Выпуски ролей (+10 more)

### Community 24 - "Работа с JEBIGA"
Cohesion: 0.11
Nodes (18): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как перенести расширения (+10 more)

### Community 25 - "connections.py"
Cohesion: 0.19
Nodes (20): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+12 more)

### Community 26 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда разработки (+5 more)

### Community 27 - "JEBIGA-NNN"
Cohesion: 0.15
Nodes (12): JEBIGA-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 28 - "adapter_catalog.py"
Cohesion: 0.33
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 29 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 30 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 31 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.07
Nodes (26): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+18 more)

### Community 32 - "profiles"
Cohesion: 0.07
Nodes (34): profiles(), state_transitions, stock_reservation, jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer (+26 more)

### Community 33 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 34 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 35 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 36 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 37 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 38 - "Разработка JEBIGA"
Cohesion: 0.29
Nodes (7): Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 39 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 40 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 41 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 42 - "Как передать результат"
Cohesion: 0.50
Nodes (4): Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение

### Community 43 - "Среды исполнения и модели"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как настроить Grok для сотрудника, Как подключить среду, Как узнать, что доступно, Когда нужен ключ API, Среды исполнения и модели

## Knowledge Gaps
- **29 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 273 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `teams.py`, `Как создать и подключить свой адаптер`, `__init__.py`, `jebiga.py`, `JEBIGA`, `До переименования`, `Как передать результат`, `workspace.py`, `Работа с JEBIGA`, `Кадровая служба команды`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 29 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `teams.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05929989550679206 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11194029850746269 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `jebiga.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._