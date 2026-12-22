# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 290 nodes · 665 edges · 16 communities (10 shown, 6 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 16 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- update_graph.py
- interview.py
- TestInterview
- TestADE
- TestGitHooks
- TestReleases
- interface
- install_git_hooks.sh
- CHANGELOG.md
- Как работает команда ADE
- ADE-NNN
- add_roles
- Работа с ADE в Codex

## God Nodes (most connected - your core abstractions)
1. `add_roles()` - 34 edges
2. `check_path()` - 23 edges
3. `TestADE` - 17 edges
4. `main()` - 17 edges
5. `TestInterview` - 15 edges
6. `new_task()` - 15 edges
7. `agent_brief()` - 14 edges
8. `install_pack()` - 13 edges
9. `TestGitHooks` - 12 edges
10. `TestReleases` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tools/update_graph.py
- `Один ход` --references--> `wrap()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tests/test_interview.py
- `add_roles()` --reads--> `ade_design_reviewer`  [EXTRACTED]
  .agents/skills/ade/scripts/ade.py → roles/architecture/ade_design_reviewer.toml

## Import Cycles
- None detected.

## Communities (16 total, 6 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.19
Nodes (31): agent_brief(), catalog(), check_conflicts(), check_path(), describe(), extend_task(), extension_catalog(), git() (+23 more)

### Community 1 - "update_graph.py"
Cohesion: 0.15
Nodes (7): install(), payload(), build_core(), add_catalog(), link(), build(), snapshot()

### Community 2 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 3 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, Ход работы, answer() (+5 more)

### Community 7 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 11 - "CHANGELOG.md"
Cohesion: 0.06
Nodes (38): Добавьте своего агента, Добавьте экспертизу бизнес-аналитику, Изменение и перенос, Правила формата, Проверка назначения, Свои агенты и экспертизы, Выбор команды, Начало и продолжение (+30 more)

### Community 12 - "Как работает команда ADE"
Cohesion: 0.18
Nodes (11): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает команда ADE, Как развивается ADE, Пример от запроса до приёмки (+3 more)

### Community 13 - "ADE-NNN"
Cohesion: 0.22
Nodes (9): ADE-NNN, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления, Решение и план (+1 more)

### Community 14 - "add_roles"
Cohesion: 0.08
Nodes (29): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+21 more)

### Community 15 - "Работа с ADE в Codex"
Cohesion: 0.29
Nodes (7): Агенты Codex, Выбор установки, Интервью, Как начать и продолжить задачу, Проверка установки, Работа с ADE в Codex, Что получает проект

## Knowledge Gaps
- **28 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 109 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `revision()` connect `ade.py` to `CHANGELOG.md`, `Работа с ADE в Codex`?**
  _High betweenness centrality (0.207) - this node is a cross-community bridge._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `update_graph.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14942528735632185 - nodes in this community are weakly interconnected._
- **Why does `add_roles()` connect `add_roles` to `ade.py`?**
  _High betweenness centrality (0.163) - this node is a cross-community bridge._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12878787878787878 - nodes in this community are weakly interconnected._
- **Why does `Запись` connect `TestInterview` to `ade.py`, `update_graph.py`, `interview.py`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **Should `CHANGELOG.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05714285714285714 - nodes in this community are weakly interconnected._