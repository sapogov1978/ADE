# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 393 nodes · 955 edges · 17 communities (15 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- test_releases.py
- interview.py
- Roster
- TestReleases
- teams.py
- TestADE
- TestInterview
- interface
- CHANGELOG.md
- Как работает команда ADE
- ADE-NNN
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- profiles
- Работа с ADE в Codex
- Разработка ADE
- ADE-NNN

## God Nodes (most connected - your core abstractions)
1. `profiles()` - 37 edges
2. `checked()` - 29 edges
3. `check_path()` - 29 edges
4. `TestReleases` - 26 edges
5. `TestADE` - 22 edges
6. `main()` - 21 edges
7. `manage_staff()` - 21 edges
8. `new_task()` - 21 edges
9. `agent_brief()` - 20 edges
10. `Roster` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Как выбрать области проверки` --references--> `profiles()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  teams/development/methods/interview/interview.md → tools/update_graph.py
- `Запись` --references--> `source()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `Один ход` --references--> `wrap()`  [INFERRED]
  teams/development/methods/interview/interview.md → tests/test_interview.py

## Import Cycles
- None detected.

## Communities (17 total, 2 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.13
Nodes (53): add_roles(), agent_brief(), assign(), catalog(), check_conflicts(), check_team_methods(), current_catalog(), describe() (+45 more)

### Community 1 - "test_releases.py"
Cohesion: 0.17
Nodes (6): install(), payload(), add_catalog(), link(), build(), snapshot()

### Community 2 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 3 - "Roster"
Cohesion: 0.17
Nodes (5): commands(), now(), permission(), required(), Roster

### Community 5 - "teams.py"
Cohesion: 0.14
Nodes (15): field(), from_archive(), read(), from_folder(), load(), manifest(), read_file(), relative() (+7 more)

### Community 7 - "TestInterview"
Cohesion: 0.20
Nodes (12): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+4 more)

### Community 8 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 9 - "CHANGELOG.md"
Cohesion: 0.05
Nodes (44): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение (+36 more)

### Community 10 - "Как работает команда ADE"
Cohesion: 0.18
Nodes (11): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает команда ADE, Как развивается ADE, Пример от запроса до приёмки (+3 more)

### Community 11 - "ADE-NNN"
Cohesion: 0.20
Nodes (9): ADE-NNN, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления, Решение и план (+1 more)

### Community 12 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 13 - "profiles"
Cohesion: 0.07
Nodes (33): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+25 more)

### Community 14 - "Работа с ADE в Codex"
Cohesion: 0.22
Nodes (9): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как начать и продолжить задачу, Кто подбирает команду, Проверка установки, Работа с ADE в Codex (+1 more)

### Community 15 - "Разработка ADE"
Cohesion: 0.33
Nodes (6): Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Разработка ADE, Сборка выпусков

### Community 16 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

## Knowledge Gaps
- **28 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 137 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `revision()` connect `ade.py` to `Работа с ADE в Codex`?**
  _High betweenness centrality (0.210) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `check_path()` (e.g. with `add_roles()` and `agent_brief()`) actually correct?**
  _`check_path()` has 23 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13497267759562842 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `ade.py`, `TestInterview`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12941176470588237 - nodes in this community are weakly interconnected._
- **Why does `Разработка ADE` connect `Разработка ADE` to `ade.py`, `CHANGELOG.md`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._