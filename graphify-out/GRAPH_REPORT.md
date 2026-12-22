# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 326 nodes · 783 edges · 15 communities (13 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 38 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- build_release.py
- interview.py
- teams.py
- TestInterview
- TestADE
- TestReleases
- interface
- README.md
- Как работает команда ADE
- ADE-NNN
- add_roles
- Работа с ADE в Codex
- ADE-NNN
- Разработка ADE

## God Nodes (most connected - your core abstractions)
1. `add_roles()` - 37 edges
2. `check_path()` - 28 edges
3. `checked()` - 26 edges
4. `new_task()` - 22 edges
5. `TestADE` - 20 edges
6. `agent_brief()` - 19 edges
7. `main()` - 18 edges
8. `TestInterview` - 15 edges
9. `TestReleases` - 15 edges
10. `team_catalog()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  teams/development/methods/interview/interview.md → tools/update_graph.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `source()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `Как пополнить каталог` --references--> `local()`  [INFERRED]
  docs/development.md → .agents/skills/ade/scripts/ade.py

## Import Cycles
- None detected.

## Communities (15 total, 2 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.17
Nodes (41): agent_brief(), assign(), catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog() (+33 more)

### Community 1 - "build_release.py"
Cohesion: 0.13
Nodes (10): install(), payload(), archive(), build_agent(), build_core(), build_team(), add_catalog(), link() (+2 more)

### Community 2 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 3 - "teams.py"
Cohesion: 0.17
Nodes (14): team_catalog(), local(), read(), register(), field(), from_archive(), read(), from_folder() (+6 more)

### Community 4 - "TestInterview"
Cohesion: 0.20
Nodes (12): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+4 more)

### Community 7 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 8 - "README.md"
Cohesion: 0.06
Nodes (35): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, ADE, Выбор команды, Выполнение, Основное архитектурное решение (+27 more)

### Community 9 - "Как работает команда ADE"
Cohesion: 0.18
Nodes (11): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает команда ADE, Как развивается ADE, Пример от запроса до приёмки (+3 more)

### Community 10 - "ADE-NNN"
Cohesion: 0.20
Nodes (9): ADE-NNN, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления, Решение и план (+1 more)

### Community 11 - "add_roles"
Cohesion: 0.07
Nodes (32): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+24 more)

### Community 12 - "Работа с ADE в Codex"
Cohesion: 0.25
Nodes (8): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как начать и продолжить задачу, Проверка установки, Работа с ADE в Codex, Что получает проект

### Community 13 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 14 - "Разработка ADE"
Cohesion: 0.29
Nodes (7): Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Разработка ADE, Сборка выпусков

## Knowledge Gaps
- **28 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 116 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `revision()` connect `ade.py` to `Работа с ADE в Codex`, `Разработка ADE`?**
  _High betweenness centrality (0.221) - this node is a cross-community bridge._
- **Are the 22 inferred relationships involving `check_path()` (e.g. with `add_roles()` and `agent_brief()`) actually correct?**
  _`check_path()` has 22 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `build_release.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13118279569892474 - nodes in this community are weakly interconnected._
- **Why does `add_roles()` connect `add_roles` to `ade.py`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1265597147950089 - nodes in this community are weakly interconnected._
- **Why does `Разработка ADE` connect `Разработка ADE` to `README.md`?**
  _High betweenness centrality (0.136) - this node is a cross-community bridge._