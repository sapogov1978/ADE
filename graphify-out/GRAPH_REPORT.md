# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 835 nodes · 2222 edges · 41 communities (33 shown, 8 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 109 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- Ledger
- sys
- runtime.py
- __init__.py
- TestReleases
- _api.py
- interview.py
- TestADE
- TestRuntime
- TestInterview
- workspace.py
- TestWorkspace
- TestBudget
- TestQualification
- AdapterTests
- ProviderTests
- interface
- profiles
- TransportTests
- CHANGELOG.md
- context
- connections.py
- Как работает ADE
- Работа с ADE
- ADE-NNN
- adapter_catalog.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Кадровая служба команды
- ADR-0006. Независимость ADE от модели и среды исполнения
- Как проверить универсальность решения ADE
- Среды исполнения и модели
- ADE-NNN
- ADR-0005. Границы Core, общая память и обмен данными
- json
- ADE
- 2026-12-22
- Бюджет проекта

## God Nodes (most connected - your core abstractions)
1. `checked()` - 58 edges
2. `profiles()` - 36 edges
3. `TestReleases` - 33 edges
4. `check_path()` - 33 edges
5. `main()` - 29 edges
6. `Ledger` - 25 edges
7. `TestADE` - 23 edges
8. `new_task()` - 22 edges
9. `agent_brief()` - 21 edges
10. `Registry` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/runtime.py
- `Запись` --references--> `source()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `Один ход` --references--> `wrap()`  [INFERRED]
  teams/development/methods/interview/interview.md → tests/test_interview.py
- `Запись` --references--> `link()`  [INFERRED]
  teams/development/methods/interview/interview.md → tools/update_graph.py

## Import Cycles
- None detected.

## Communities (41 total, 8 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.09
Nodes (62): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+54 more)

### Community 1 - "Ledger"
Cohesion: 0.08
Nodes (20): amount(), commands(), display(), forecast(), Ledger, quantities(), commands(), manage_budget() (+12 more)

### Community 2 - "sys"
Cohesion: 0.12
Nodes (4): handle(), add_catalog(), build(), snapshot()

### Community 3 - "runtime.py"
Cohesion: 0.20
Nodes (18): blocked(), describe(), discover(), dispatch(), invoke(), manage(), now(), output() (+10 more)

### Community 4 - "__init__.py"
Cohesion: 0.09
Nodes (24): before_brief(), before_result(), check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), prepare_run() (+16 more)

### Community 6 - "_api.py"
Cohesion: 0.08
Nodes (17): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+9 more)

### Community 7 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 9 - "TestRuntime"
Cohesion: 0.31
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 10 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 11 - "workspace.py"
Cohesion: 0.22
Nodes (17): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+9 more)

### Community 17 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 18 - "profiles"
Cohesion: 0.07
Nodes (34): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+26 more)

### Community 20 - "CHANGELOG.md"
Cohesion: 0.08
Nodes (36): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Основное архитектурное решение, Память проекта (+28 more)

### Community 21 - "context"
Cohesion: 0.12
Nodes (21): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения (+13 more)

### Community 22 - "connections.py"
Cohesion: 0.26
Nodes (13): entry(), credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers() (+5 more)

### Community 23 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 24 - "Работа с ADE"
Cohesion: 0.15
Nodes (13): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как поручить проверку другой модели (+5 more)

### Community 25 - "ADE-NNN"
Cohesion: 0.15
Nodes (12): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 26 - "adapter_catalog.py"
Cohesion: 0.29
Nodes (8): commands(), discover(), load(), manage(), metadata(), path_for(), commands(), build_adapter()

### Community 27 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 28 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 29 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 30 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 31 - "Кадровая служба команды"
Cohesion: 0.25
Nodes (8): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Обучение и обновление, Повторная проверка

### Community 32 - "ADR-0006. Независимость ADE от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость ADE от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 33 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 34 - "Среды исполнения и модели"
Cohesion: 0.33
Nodes (6): Как вызвать тестировщика на Grok, Как выполнить задание, Как подключить среду, Как узнать, что доступно, Когда нужен ключ API, Среды исполнения и модели

### Community 35 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 36 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 37 - "json"
Cohesion: 0.23
Nodes (9): install(), module_payload(), payload(), archive(), build_agent(), build_catalog(), build_core(), build_module() (+1 more)

### Community 38 - "ADE"
Cohesion: 0.50
Nodes (4): ADE, Выбор команды, Выбор подключения, Свой адаптер

### Community 39 - "2026-12-22"
Cohesion: 0.67
Nodes (3): 2026-12-21, 2026-12-22, Журнал изменений ADE

### Community 40 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

## Knowledge Gaps
- **29 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 251 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `Ledger`, `__init__.py`, `_api.py`, `2026-12-22`, `workspace.py`, `Как создать и подключить свой адаптер`, `Кадровая служба команды`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 27 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09224109224109224 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `Ledger` be split into smaller, more focused modules?**
  _Cohesion score 0.07715260017050299 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `ade.py`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._