# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 214 nodes · 444 edges · 13 communities (8 shown, 5 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 13 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interview.py
- update_graph.py
- TestInterview
- ade.py
- TestADE
- TestGitHooks
- interface
- install_git_hooks.sh
- ADE-NNN
- Как работает команда ADE
- add_roles

## God Nodes (most connected - your core abstractions)
1. `add_roles()` - 32 edges
2. `TestInterview` - 15 edges
3. `TestADE` - 15 edges
4. `check_path()` - 13 edges
5. `TestGitHooks` - 12 edges
6. `read_profile()` - 12 edges
7. `question()` - 12 edges
8. `amend()` - 11 edges
9. `method()` - 11 edges
10. `answer()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Запись` --references--> `link()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tools/update_graph.py
- `Один ход` --references--> `wrap()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tests/test_interview.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  README.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  README.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `answer()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tests/test_interview.py

## Import Cycles
- None detected.

## Communities (13 total, 5 thin omitted)

### Community 0 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 1 - "update_graph.py"
Cohesion: 0.19
Nodes (5): install(), add_catalog(), link(), build(), snapshot()

### Community 2 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, Ход работы, answer() (+5 more)

### Community 3 - "ade.py"
Cohesion: 0.15
Nodes (22): catalog(), check_path(), describe(), git(), index(), local_profiles(), main(), new_task() (+14 more)

### Community 6 - "interface"
Cohesion: 0.40
Nodes (4): interface, default_prompt, display_name, short_description

### Community 10 - "ADE-NNN"
Cohesion: 0.08
Nodes (21): ADE-NNN, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления, Решение и план (+13 more)

### Community 11 - "Как работает команда ADE"
Cohesion: 0.20
Nodes (10): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает команда ADE, Пример от запроса до приёмки, Пример разработки механики для пинг-понга (+2 more)

### Community 12 - "add_roles"
Cohesion: 0.07
Nodes (27): ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer, ade_backend, ade_database (+19 more)

## Knowledge Gaps
- **31 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 85 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `add_roles()` connect `add_roles` to `ade.py`?**
  _High betweenness centrality (0.217) - this node is a cross-community bridge._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1319073083778966 - nodes in this community are weakly interconnected._
- **Why does `ADE` connect `ade.py` to `ADE-NNN`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1476923076923077 - nodes in this community are weakly interconnected._
- **Why does `Запись` connect `TestInterview` to `interview.py`, `update_graph.py`, `ade.py`?**
  _High betweenness centrality (0.151) - this node is a cross-community bridge._
- **Should `ADE-NNN` be split into smaller, more focused modules?**
  _Cohesion score 0.08465608465608465 - nodes in this community are weakly interconnected._