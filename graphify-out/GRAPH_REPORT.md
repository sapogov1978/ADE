# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 243 nodes · 530 edges · 15 communities (9 shown, 6 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 15 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- update_graph.py
- interview.py
- ade.py
- TestInterview
- TestADE
- TestGitHooks
- interface
- TestReleases
- install_git_hooks.sh
- ADE-NNN
- ADE
- Как работает команда ADE
- add_roles

## God Nodes (most connected - your core abstractions)
1. `add_roles()` - 32 edges
2. `check_path()` - 18 edges
3. `TestInterview` - 15 edges
4. `TestADE` - 15 edges
5. `TestGitHooks` - 12 edges
6. `read_profile()` - 12 edges
7. `main()` - 12 edges
8. `question()` - 12 edges
9. `amend()` - 11 edges
10. `method()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  README.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  README.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tools/update_graph.py
- `Один ход` --references--> `wrap()`  [INFERRED]
  .agents/skills/ade/references/interview.md → tests/test_interview.py
- `add_roles()` --reads--> `ade_design_reviewer`  [EXTRACTED]
  .agents/skills/ade/scripts/ade.py → roles/architecture/ade_design_reviewer.toml

## Import Cycles
- None detected.

## Communities (15 total, 6 thin omitted)

### Community 0 - "update_graph.py"
Cohesion: 0.15
Nodes (7): install(), payload(), build_core(), build_roles(), add_catalog(), build(), snapshot()

### Community 1 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 2 - "ade.py"
Cohesion: 0.28
Nodes (20): catalog(), check_path(), describe(), extend_task(), git(), index(), install_roles(), installed_roles() (+12 more)

### Community 3 - "TestInterview"
Cohesion: 0.18
Nodes (14): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, Ход работы, answer() (+6 more)

### Community 6 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 11 - "ADE-NNN"
Cohesion: 0.07
Nodes (24): ADE-NNN, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления, Решение и план (+16 more)

### Community 12 - "ADE"
Cohesion: 0.18
Nodes (11): ADE, ADE Core, Агенты Codex, Интервью, Как пополнить каталог, Первый запуск, Проверка автора коммитов, Проверка установки (+3 more)

### Community 13 - "Как работает команда ADE"
Cohesion: 0.20
Nodes (10): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает команда ADE, Пример от запроса до приёмки, Пример разработки механики для пинг-понга (+2 more)

### Community 14 - "add_roles"
Cohesion: 0.07
Nodes (27): ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer, ade_backend, ade_database (+19 more)

## Knowledge Gaps
- **31 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 91 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `add_roles()` connect `add_roles` to `ade.py`?**
  _High betweenness centrality (0.192) - this node is a cross-community bridge._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `update_graph.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1471264367816092 - nodes in this community are weakly interconnected._
- **Why does `ADE` connect `ADE` to `ADE-NNN`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1319073083778966 - nodes in this community are weakly interconnected._
- **Why does `revision()` connect `ade.py` to `ADE`?**
  _High betweenness centrality (0.175) - this node is a cross-community bridge._
- **Should `ADE-NNN` be split into smaller, more focused modules?**
  _Cohesion score 0.07459677419354839 - nodes in this community are weakly interconnected._