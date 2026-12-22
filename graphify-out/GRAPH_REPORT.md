# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 566 nodes · 1472 edges · 25 communities (21 shown, 4 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 65 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ade.py
- qualification.py
- TestReleases
- interview.py
- Ledger
- json
- Roster
- profiles
- TestADE
- TestInterview
- TestBudget
- TestQualification
- interface
- CHANGELOG.md
- Как работает ADE
- ADE-NNN
- ADE Core 0.8.0
- Работа с ADE в Codex
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Разработка ADE
- Как проверить универсальность решения ADE
- Работа с репозиторием ADE
- ADE-NNN

## God Nodes (most connected - your core abstractions)
1. `profiles()` - 40 edges
2. `checked()` - 38 edges
3. `check_path()` - 32 edges
4. `TestReleases` - 31 edges
5. `main()` - 28 edges
6. `Ledger` - 25 edges
7. `agent_brief()` - 24 edges
8. `TestADE` - 23 edges
9. `manage_staff()` - 21 edges
10. `new_task()` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Как выбрать области проверки` --references--> `profiles()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py
- `2026-12-22` --references--> `qualify()`  [INFERRED]
  CHANGELOG.md → .agents/skills/ade/scripts/ade.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `source()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py

## Import Cycles
- None detected.

## Communities (25 total, 4 thin omitted)

### Community 0 - "ade.py"
Cohesion: 0.11
Nodes (62): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), check_team_methods() (+54 more)

### Community 1 - "qualification.py"
Cohesion: 0.09
Nodes (18): commands(), digest(), levels(), proof(), read_definition(), read_log(), Registry, failures() (+10 more)

### Community 3 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 4 - "Ledger"
Cohesion: 0.14
Nodes (14): Бюджет проекта, Действия при дефиците, Подготовьте смету, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы, amount() (+6 more)

### Community 5 - "json"
Cohesion: 0.12
Nodes (10): install(), payload(), archive(), build_agent(), build_catalog(), build_core(), build_team(), add_catalog() (+2 more)

### Community 6 - "Roster"
Cohesion: 0.16
Nodes (6): commands(), now(), permission(), required(), Roster, same_method()

### Community 7 - "profiles"
Cohesion: 0.07
Nodes (34): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+26 more)

### Community 9 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 12 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 13 - "CHANGELOG.md"
Cohesion: 0.08
Nodes (35): Изменение состава, Правила формата, Пример команды из одного агента, Проверка квалификации, Свои агенты, экспертизы и команды, 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя (+27 more)

### Community 14 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 15 - "ADE-NNN"
Cohesion: 0.17
Nodes (11): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Проверки и исправления (+3 more)

### Community 16 - "ADE Core 0.8.0"
Cohesion: 0.18
Nodes (11): ADE Core 0.8.0, Бюджет проекта, Выпуски ролей, Допуск к заданию, Кадровая служба, Подключение готовой команды, Предыдущие установки, Продолжение задачи (+3 more)

### Community 17 - "Работа с ADE в Codex"
Cohesion: 0.18
Nodes (11): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как проверить допуск, Кто подбирает команду (+3 more)

### Community 18 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 19 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 20 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 22 - "Разработка ADE"
Cohesion: 0.25
Nodes (8): Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка ADE, Сборка выпусков

### Community 23 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 24 - "Работа с репозиторием ADE"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием ADE, Технические описания

### Community 25 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

## Knowledge Gaps
- **29 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 191 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `revision()` connect `ade.py` to `Работа с ADE в Codex`, `Разработка ADE`?**
  _High betweenness centrality (0.132) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1134585289514867 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `ade.py`, `TestInterview`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Should `qualification.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08597285067873303 - nodes in this community are weakly interconnected._
- **Why does `qualify()` connect `ade.py` to `CHANGELOG.md`, `profiles`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._