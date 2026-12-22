# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 886 nodes · 2393 edges · 42 communities (31 shown, 11 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 116 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- __init__.py
- ade.py
- sys
- TestReleases
- _api.py
- Ledger
- interview.py
- runtime.py
- TestADE
- TestRuntime
- TestInterview
- workspace.py
- build_release.py
- EmployeeTests
- TestWorkspace
- profiles
- TestBudget
- TestQualification
- CHANGELOG.md
- AdapterTests
- Разработка ADE
- ProviderTests
- interface
- ollama.py
- test_providers.py
- add_catalog
- ADE Core 0.13.0
- Как работает ADE
- Работа с ADE
- ADE-NNN
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость ADE от модели и среды исполнения
- Как проверить универсальность решения ADE
- ADE-NNN
- ADR-0005. Границы Core, общая память и обмен данными
- context
- ADE

## God Nodes (most connected - your core abstractions)
1. `checked()` - 60 edges
2. `profiles()` - 36 edges
3. `TestReleases` - 34 edges
4. `check_path()` - 33 edges
5. `main()` - 29 edges
6. `Ledger` - 25 edges
7. `Roster` - 23 edges
8. `TestADE` - 23 edges
9. `agent_brief()` - 22 edges
10. `new_task()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  teams/development/methods/interview/interview.md → tools/update_graph.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Подключение готовой команды` --references--> `context()`  [INFERRED]
  docs/core.md → .agents/skills/ade/scripts/policy/__init__.py
- `Предыдущие установки` --references--> `context()`  [INFERRED]
  docs/core.md → .agents/skills/ade/scripts/policy/__init__.py

## Import Cycles
- None detected.

## Communities (42 total, 11 thin omitted)

### Community 0 - "__init__.py"
Cohesion: 0.06
Nodes (36): commands(), commands(), Directory, before_brief(), before_result(), check_team_methods(), commands(), latest_methods() (+28 more)

### Community 1 - "ade.py"
Cohesion: 0.12
Nodes (56): Как написать свой адаптер, active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts() (+48 more)

### Community 2 - "sys"
Cohesion: 0.14
Nodes (3): handle(), build(), snapshot()

### Community 4 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 5 - "Ledger"
Cohesion: 0.07
Nodes (22): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+14 more)

### Community 6 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 7 - "runtime.py"
Cohesion: 0.07
Nodes (46): Как выполнить задание, Как настроить Grok для сотрудника, Как подключить среду, Как узнать, что доступно, Когда нужен ключ API, Среды исполнения и модели, commands(), discover() (+38 more)

### Community 9 - "TestRuntime"
Cohesion: 0.31
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 10 - "TestInterview"
Cohesion: 0.20
Nodes (12): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+4 more)

### Community 11 - "workspace.py"
Cohesion: 0.22
Nodes (16): analyse(), commands(), database(), entry(), graph(), identifier(), latest(), memory() (+8 more)

### Community 12 - "build_release.py"
Cohesion: 0.23
Nodes (8): install(), module_payload(), payload(), archive(), build_agent(), build_core(), build_module(), build_team()

### Community 15 - "profiles"
Cohesion: 0.05
Nodes (43): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+35 more)

### Community 18 - "CHANGELOG.md"
Cohesion: 0.09
Nodes (33): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Основное архитектурное решение, Память проекта (+25 more)

### Community 20 - "Разработка ADE"
Cohesion: 0.29
Nodes (7): Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка ADE, Сборка выпусков

### Community 22 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 26 - "ADE Core 0.13.0"
Cohesion: 0.20
Nodes (10): ADE Core 0.13.0, Выпуски ролей, Модуль управления, Подключение готовой команды, Предыдущие установки, Свои агенты и экспертизы, Сотрудники проекта, Среды исполнения (+2 more)

### Community 27 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 28 - "Работа с ADE"
Cohesion: 0.15
Nodes (13): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как поручить проверку команде (+5 more)

### Community 29 - "ADE-NNN"
Cohesion: 0.15
Nodes (12): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 30 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 31 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 32 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 33 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 34 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 35 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 36 - "ADR-0006. Независимость ADE от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость ADE от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 37 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 38 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 40 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 41 - "context"
Cohesion: 0.16
Nodes (14): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения (+6 more)

### Community 42 - "ADE"
Cohesion: 0.40
Nodes (5): ADE, Выбор команды, Выбор подключения, Выполнение, Свой адаптер

## Knowledge Gaps
- **29 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 266 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `__init__.py`, `ade.py`, `Как создать и подключить свой адаптер`, `Ledger`, `ADE`, `workspace.py`, `ADE Core 0.13.0`, `Кадровая служба команды`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 27 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06409130816505706 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12027972027972028 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `ade.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._