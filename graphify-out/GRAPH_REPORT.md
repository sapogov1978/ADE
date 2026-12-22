# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 639 nodes · 1668 edges · 25 communities (20 shown, 5 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 88 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- __init__.py
- sys
- profiles
- TestReleases
- teams.py
- Ledger
- interview.py
- TestADE
- TestInterview
- workspace.py
- TestBudget
- TestQualification
- TestWorkspace
- interface
- CHANGELOG.md
- Как работает ADE
- ADE-NNN
- Работа с ADE в Codex
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как проверить универсальность решения ADE
- Разработка ADE
- ADE-NNN

## God Nodes (most connected - your core abstractions)
1. `checked()` - 42 edges
2. `profiles()` - 37 edges
3. `TestReleases` - 32 edges
4. `check_path()` - 32 edges
5. `Ledger` - 25 edges
6. `TestADE` - 23 edges
7. `main()` - 23 edges
8. `new_task()` - 22 edges
9. `agent_brief()` - 20 edges
10. `Roster` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Как выбрать области проверки` --references--> `profiles()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `source()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `2026-12-22` --references--> `qualify()`  [INFERRED]
  CHANGELOG.md → .agents/skills/ade/scripts/policy/__init__.py
- `Предыдущие установки` --references--> `context()`  [INFERRED]
  docs/core.md → .agents/skills/ade/scripts/policy/__init__.py

## Import Cycles
- None detected.

## Communities (25 total, 5 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.12
Nodes (58): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+50 more)

### Community 1 - "__init__.py"
Cohesion: 0.09
Nodes (24): commands(), before_brief(), before_result(), check_team_methods(), commands(), latest_methods(), manage_staff(), candidate() (+16 more)

### Community 2 - "sys"
Cohesion: 0.11
Nodes (11): install(), module_payload(), payload(), archive(), build_agent(), build_core(), build_module(), build_team() (+3 more)

### Community 3 - "profiles"
Cohesion: 0.07
Nodes (34): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+26 more)

### Community 5 - "teams.py"
Cohesion: 0.09
Nodes (19): validate_team(), digest(), levels(), proof(), read_definition(), read_log(), Registry, failures() (+11 more)

### Community 6 - "Ledger"
Cohesion: 0.14
Nodes (14): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+6 more)

### Community 7 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 9 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 10 - "workspace.py"
Cohesion: 0.05
Nodes (52): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Актуальность, Возврат и снятие экспертизы, Запрос на подбор (+44 more)

### Community 14 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 15 - "CHANGELOG.md"
Cohesion: 0.11
Nodes (27): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Как проверить квалификацию исполнителя, Основное архитектурное решение, Память проекта, Перед коммитом и отправкой (+19 more)

### Community 16 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 17 - "ADE-NNN"
Cohesion: 0.15
Nodes (12): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 18 - "Работа с ADE в Codex"
Cohesion: 0.17
Nodes (12): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как проверить допуск (+4 more)

### Community 19 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 20 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 21 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 22 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 24 - "Разработка ADE"
Cohesion: 0.29
Nodes (7): Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка ADE, Сборка выпусков

### Community 25 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

## Knowledge Gaps
- **29 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 199 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `entry()` connect `workspace.py` to `ade.py`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11533242876526459 - nodes in this community are weakly interconnected._
- **Why does `Кадровая служба команды` connect `workspace.py` to `CHANGELOG.md`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08788159111933395 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._