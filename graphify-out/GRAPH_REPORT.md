# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 264 nodes · 598 edges · 15 communities (9 shown, 6 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 15 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interview.py
- update_graph.py
- ade.py
- TestInterview
- TestADE
- TestGitHooks
- TestReleases
- interface
- install_git_hooks.sh
- CHANGELOG.md
- Как работает команда ADE
- add_roles
- ADE-NNN

## God Nodes (most connected - your core abstractions)
1. `add_roles()` - 32 edges
2. `check_path()` - 22 edges
3. `TestADE` - 16 edges
4. `TestInterview` - 15 edges
5. `main()` - 14 edges
6. `new_task()` - 13 edges
7. `topic_catalog()` - 13 edges
8. `TestGitHooks` - 12 edges
9. `read_profile()` - 12 edges
10. `question()` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Запись` --references--> `link()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tools/update_graph.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Один ход` --references--> `wrap()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tests/test_interview.py
- `add_roles()` --reads--> `ade_design_reviewer`  [EXTRACTED]
  .agents/skills/ade/scripts/ade.py → roles/architecture/ade_design_reviewer.toml

## Import Cycles
- None detected.

## Communities (15 total, 6 thin omitted)

### Community 0 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 1 - "update_graph.py"
Cohesion: 0.15
Nodes (8): install(), payload(), build_catalog(), build_core(), add_catalog(), link(), build(), snapshot()

### Community 2 - "ade.py"
Cohesion: 0.23
Nodes (25): agent_brief(), catalog(), check_path(), describe(), extend_task(), git(), index(), install_pack() (+17 more)

### Community 3 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, Ход работы, answer() (+5 more)

### Community 7 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 11 - "CHANGELOG.md"
Cohesion: 0.06
Nodes (31): Выбор команды, Начало и продолжение, ПМ в основном чате, Сквозные службы, Память проекта, Перед коммитом и отправкой, Перед началом работы, Работа с репозиторием ADE (+23 more)

### Community 12 - "Как работает команда ADE"
Cohesion: 0.18
Nodes (11): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает команда ADE, Как развивается ADE, Пример от запроса до приёмки (+3 more)

### Community 13 - "add_roles"
Cohesion: 0.08
Nodes (29): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+21 more)

### Community 14 - "ADE-NNN"
Cohesion: 0.22
Nodes (9): ADE-NNN, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления, Решение и план (+1 more)

## Knowledge Gaps
- **28 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 96 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `revision()` connect `ade.py` to `CHANGELOG.md`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12773109243697478 - nodes in this community are weakly interconnected._
- **Why does `add_roles()` connect `add_roles` to `ade.py`?**
  _High betweenness centrality (0.177) - this node is a cross-community bridge._
- **Should `update_graph.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1477832512315271 - nodes in this community are weakly interconnected._
- **Why does `Запись` connect `TestInterview` to `interview.py`, `update_graph.py`, `ade.py`?**
  _High betweenness centrality (0.132) - this node is a cross-community bridge._
- **Should `CHANGELOG.md` be split into smaller, more focused modules?**
  _Cohesion score 0.06341463414634146 - nodes in this community are weakly interconnected._