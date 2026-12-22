# Graph Report - ADE  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 801 nodes · 2131 edges · 37 communities (29 shown, 8 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 108 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- sys
- ade.py
- Ledger
- TestReleases
- _api.py
- __init__.py
- CHANGELOG.md
- interview.py
- TestADE
- TestRuntime
- TestInterview
- context
- Team
- TestWorkspace
- TestBudget
- TestQualification
- ProviderTests
- interface
- test_providers.py
- ollama.py
- Как работает ADE
- Работа с ADE
- ADE-NNN
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- profiles
- runtime.py
- Как проверить универсальность решения ADE
- ADE-NNN
- json
- build_release.py
- connections.py
- message
- Кадровая служба команды
- Среды исполнения и модели
- ADR-0005. Границы Core, общая память и обмен данными

## God Nodes (most connected - your core abstractions)
1. `checked()` - 54 edges
2. `profiles()` - 36 edges
3. `TestReleases` - 33 edges
4. `check_path()` - 33 edges
5. `main()` - 29 edges
6. `Ledger` - 25 edges
7. `TestADE` - 23 edges
8. `new_task()` - 22 edges
9. `agent_brief()` - 21 edges
10. `Registry` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/runtime.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/ade/scripts/ade.py
- `Запись` --references--> `link()`  [INFERRED]
  teams/development/methods/interview/interview.md → tools/update_graph.py
- `Запись` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/runtime.py
- `Запись` --references--> `source()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/ade/scripts/ade.py

## Import Cycles
- None detected.

## Communities (37 total, 8 thin omitted)

### Community 0 - "sys"
Cohesion: 0.13
Nodes (5): handle(), add_catalog(), link(), build(), snapshot()

### Community 1 - "ade.py"
Cohesion: 0.10
Nodes (60): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+52 more)

### Community 2 - "Ledger"
Cohesion: 0.09
Nodes (16): amount(), display(), forecast(), Ledger, quantities(), digest(), levels(), proof() (+8 more)

### Community 4 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 5 - "__init__.py"
Cohesion: 0.08
Nodes (29): commands(), before_brief(), before_result(), check_team_methods(), commands(), latest_methods(), manage_budget(), manage_staff() (+21 more)

### Community 6 - "CHANGELOG.md"
Cohesion: 0.07
Nodes (45): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+37 more)

### Community 7 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 9 - "TestRuntime"
Cohesion: 0.31
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 10 - "TestInterview"
Cohesion: 0.20
Nodes (12): Запись, Интервью ADE, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+4 more)

### Community 11 - "context"
Cohesion: 0.12
Nodes (20): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения (+12 more)

### Community 17 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 19 - "ollama.py"
Cohesion: 0.25
Nodes (6): api(), handle(), Интерфейс 1, Как подключить свой модуль правил, Проверка в отдельном проекте, Формат архива

### Community 20 - "Как работает ADE"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает ADE, Как развивается ADE, Команда разработки (+5 more)

### Community 21 - "Работа с ADE"
Cohesion: 0.15
Nodes (13): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как поручить проверку другой модели (+5 more)

### Community 22 - "ADE-NNN"
Cohesion: 0.15
Nodes (12): ADE-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 23 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 24 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 25 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 26 - "profiles"
Cohesion: 0.07
Nodes (34): state_transitions, stock_reservation, ade_design_reviewer, ade_game_designer, ade_system_architect, ade_technologist, ade_ui_designer, ade_ux_designer (+26 more)

### Community 27 - "runtime.py"
Cohesion: 0.13
Nodes (25): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, blocked(), commands() (+17 more)

### Community 28 - "Как проверить универсальность решения ADE"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения ADE, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 29 - "ADE-NNN"
Cohesion: 0.33
Nodes (5): ADE-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 30 - "json"
Cohesion: 0.25
Nodes (13): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+5 more)

### Community 31 - "build_release.py"
Cohesion: 0.18
Nodes (10): install(), module_payload(), payload(), archive(), build_adapter(), build_agent(), build_catalog(), build_core() (+2 more)

### Community 32 - "connections.py"
Cohesion: 0.28
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 33 - "message"
Cohesion: 0.20
Nodes (10): message(), positive(), ADE, Выбор команды, Выбор подключения, Выполнение, 2026-12-21, 2026-12-22 (+2 more)

### Community 34 - "Кадровая служба команды"
Cohesion: 0.25
Nodes (8): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Обучение и обновление, Повторная проверка

### Community 35 - "Среды исполнения и модели"
Cohesion: 0.29
Nodes (7): Как вызвать тестировщика на Grok, Как выполнить задание, Как написать свой адаптер, Как подключить среду, Как узнать, что доступно, Когда нужен ключ API, Среды исполнения и модели

### Community 36 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

## Knowledge Gaps
- **29 isolated node(s):** `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect`, `ade_technologist`, `ade_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 244 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `entry()` connect `json` to `Кадровая служба команды`, `context`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 27 inferred relationships involving `check_path()` (e.g. with `active_methods()` and `add_roles()`) actually correct?**
  _`check_path()` has 27 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ade_design_reviewer`, `ade_game_designer`, `ade_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `sys` be split into smaller, more focused modules?**
  _Cohesion score 0.13368983957219252 - nodes in this community are weakly interconnected._
- **Why does `Кадровая служба команды` connect `Кадровая служба команды` to `CHANGELOG.md`, `json`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Should `ade.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10107367641614216 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._