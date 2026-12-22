# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 495 nodes · 1251 edges · 22 communities (19 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 61 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- qualification.py
- json
- TestReleases
- interview.py
- Roster
- TestADE
- TestInterview
- CHANGELOG.md
- TestQualification
- interface
- Как работает ADE
- ADE-NNN
- ADE Core 0.7.0
- Работа с ADE в Codex
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Кадровая служба команды
- Как проверить универсальность решения ADE
- profiles
- teams.py
- ADE-NNN

## God Nodes (most connected - your core abstractions)
1. `profiles()` - 39 edges
2. `checked()` - 34 edges
3. `check_path()` - 31 edges
4. `TestReleases` - 29 edges
5. `main()` - 26 edges
6. `TestADE` - 23 edges
7. `agent_brief()` - 23 edges
8. `new_task()` - 21 edges
9. `manage_staff()` - 20 edges
10. `Roster` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Как выбрать области проверки` --references--> `profiles()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `2026-12-22` --references--> `qualify()`  [INFERRED]
  CHANGELOG.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  teams/development/methods/interview/interview.md → tools/update_graph.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/ade/scripts/ade.py

## Import Cycles
- None detected.

## Communities (22 total, 3 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.13
Nodes (55): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), check_team_methods() (+47 more)

### Community 1 - "qualification.py"
Cohesion: 0.13
Nodes (12): commands(), digest(), levels(), proof(), read_definition(), read_log(), Registry, failures() (+4 more)

### Community 2 - "json"
Cohesion: 0.12
Nodes (11): install(), payload(), archive(), build_agent(), build_catalog(), build_core(), build_team(), add_catalog() (+3 more)

### Community 4 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 5 - "Roster"
Cohesion: 0.17
Nodes (6): commands(), now(), permission(), required(), Roster, same_method()

### Community 7 - "TestInterview"
Cohesion: 0.20
Nodes (12): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+4 more)

### Community 8 - "CHANGELOG.md"
Cohesion: 0.08
Nodes (34): Изменение состава, Правила формата, Пример команды из одного агента, Проверка квалификации, Свои агенты, экспертизы и команды, 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя (+26 more)

### Community 10 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 11 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 12 - "ADE-NNN"
Cohesion: 0.18
Nodes (10): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления (+2 more)

### Community 13 - "ADE Core 0.7.0"
Cohesion: 0.20
Nodes (10): ADE Core 0.7.0, Выпуски ролей, Допуск к заданию, Кадровая служба, Подключение готовой команды, Предыдущие установки, Продолжение задачи, Свои агенты и экспертизы (+2 more)

### Community 14 - "Работа с ADE в Codex"
Cohesion: 0.20
Nodes (10): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как начать и продолжить задачу, Как проверить допуск, Кто подбирает команду, Проверка установки (+2 more)

### Community 15 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 16 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 17 - "Кадровая служба команды"
Cohesion: 0.25
Nodes (8): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Обучение и обновление, Повторная проверка

### Community 18 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 19 - "profiles"
Cohesion: 0.07
Nodes (33): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+25 more)

### Community 20 - "teams.py"
Cohesion: 0.11
Nodes (21): team_catalog(), local(), read(), register(), field(), from_archive(), read(), from_folder() (+13 more)

### Community 21 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

## Knowledge Gaps
- **28 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 170 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `revision()` connect `ade.py` to `teams.py`, `Работа с ADE в Codex`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 25 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12896825396825398 - nodes in this community are weakly interconnected._
- **Why does `qualify()` connect `ade.py` to `CHANGELOG.md`, `profiles`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Should `qualification.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13213213213213212 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `ade.py`, `TestInterview`?**
  _High betweenness centrality (0.117) - this node is a cross-community bridge._