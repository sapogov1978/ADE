# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 726 nodes · 1949 edges · 34 communities (29 shown, 5 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 108 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Ledger
- json
- ade.py
- __init__.py
- interview.py
- TestReleases
- CHANGELOG.md
- TestADE
- TestRuntime
- TestInterview
- workspace.py
- TestWorkspace
- TestBudget
- TestQualification
- interface
- context
- Как работает ADE
- ADE-NNN
- Работа с ADE
- 2026-12-22
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0003. Модель компетенций и квалификационных требований
- Бюджет проекта
- Кадровая служба команды
- ADR-0006. Независимость ADE от модели и среды исполнения
- Как проверить универсальность решения ADE
- ADR-0005. Границы Core, общая память и обмен данными
- Разработка ADE
- ADE-NNN
- Свои агенты, экспертизы и команды
- Как написать свой адаптер
- profiles
- teams.py
- ADR-0002. Управление составом команды и жизненным циклом компетенций

## God Nodes (most connected - your core abstractions)
1. `checked()` - 49 edges
2. `profiles()` - 37 edges
3. `TestReleases` - 33 edges
4. `check_path()` - 33 edges
5. `main()` - 28 edges
6. `Ledger` - 25 edges
7. `TestADE` - 23 edges
8. `new_task()` - 22 edges
9. `agent_brief()` - 21 edges
10. `Registry` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Как написать свой адаптер` --references--> `api()`  [INFERRED]
  .agents/skills/ade/references/runtime.md → adapters/ollama.py
- `Запись` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/runtime.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/runtime.py

## Import Cycles
- None detected.

## Communities (34 total, 5 thin omitted)

### Community 0 - "Ledger"
Cohesion: 0.08
Nodes (21): amount(), commands(), display(), forecast(), Ledger, quantities(), commands(), manage_budget() (+13 more)

### Community 1 - "json"
Cohesion: 0.07
Nodes (26): handle(), api(), handle(), blocked(), commands(), describe(), dispatch(), invoke() (+18 more)

### Community 2 - "ade.py"
Cohesion: 0.12
Nodes (55): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+47 more)

### Community 3 - "__init__.py"
Cohesion: 0.08
Nodes (28): before_brief(), before_result(), check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), prepare_run() (+20 more)

### Community 4 - "interview.py"
Cohesion: 0.13
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 6 - "CHANGELOG.md"
Cohesion: 0.12
Nodes (24): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Основное архитектурное решение, Память проекта (+16 more)

### Community 8 - "TestRuntime"
Cohesion: 0.31
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 9 - "TestInterview"
Cohesion: 0.19
Nodes (13): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 10 - "workspace.py"
Cohesion: 0.19
Nodes (15): analyse(), commands(), entry(), graph(), identifier(), latest(), memory(), message() (+7 more)

### Community 14 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 15 - "context"
Cohesion: 0.15
Nodes (17): Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение, context(), ADE Core 0.10.0, Выпуски ролей (+9 more)

### Community 16 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 17 - "ADE-NNN"
Cohesion: 0.15
Nodes (12): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 18 - "Работа с ADE"
Cohesion: 0.17
Nodes (12): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как проверить допуск (+4 more)

### Community 19 - "2026-12-22"
Cohesion: 0.67
Nodes (3): 2026-12-21, 2026-12-22, Журнал изменений ADE

### Community 20 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 21 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 22 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 23 - "Кадровая служба команды"
Cohesion: 0.25
Nodes (8): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Обучение и обновление, Повторная проверка

### Community 24 - "ADR-0006. Независимость ADE от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость ADE от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 25 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 26 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 27 - "Разработка ADE"
Cohesion: 0.29
Nodes (7): Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка ADE, Сборка выпусков

### Community 28 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 29 - "Свои агенты, экспертизы и команды"
Cohesion: 0.50
Nodes (4): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды

### Community 30 - "Как написать свой адаптер"
Cohesion: 0.50
Nodes (4): Как выполнить задание, Как написать свой адаптер, Как подключить среду, Среды исполнения и модели

### Community 31 - "profiles"
Cohesion: 0.07
Nodes (34): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+26 more)

### Community 32 - "teams.py"
Cohesion: 0.13
Nodes (16): field(), from_archive(), read(), from_folder(), load(), manifest(), read_file(), relative() (+8 more)

### Community 33 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

## Knowledge Gaps
- **29 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 219 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestReleases` connect `TestReleases` to `json`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 27 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Ledger` be split into smaller, more focused modules?**
  _Cohesion score 0.08005427408412483 - nodes in this community are weakly interconnected._
- **Why does `entry()` connect `workspace.py` to `json`, `Свои агенты, экспертизы и команды`, `Кадровая служба команды`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.07289002557544758 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `TestInterview`, `ade.py`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._