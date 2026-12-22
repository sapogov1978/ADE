# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 915 nodes · 2475 edges · 44 communities (35 shown, 9 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 121 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- jebiga.py
- Ledger
- __init__.py
- sys
- TestReleases
- _api.py
- interview.py
- TestRuntime
- runtime.py
- TestJEBIGA
- TestInterview
- build_release.py
- workspace.py
- EmployeeTests
- TestWorkspace
- connections.py
- TestBudget
- TestQualification
- profiles
- adapter_catalog.py
- AdapterTests
- ProviderTests
- CHANGELOG.md
- interface
- TransportTests
- context
- Разработка JEBIGA
- Работа с JEBIGA
- Как работает JEBIGA
- JEBIGA-NNN
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- json
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- ADR-0005. Границы Core, общая память и обмен данными
- JEBIGA-NNN
- JEBIGA
- До переименования
- Как передать результат
- Сотрудники проекта и назначения в команду

## God Nodes (most connected - your core abstractions)
1. `checked()` - 62 edges
2. `TestReleases` - 37 edges
3. `main()` - 36 edges
4. `profiles()` - 36 edges
5. `check_path()` - 35 edges
6. `Ledger` - 25 edges
7. `Roster` - 23 edges
8. `TestJEBIGA` - 23 edges
9. `agent_brief()` - 22 edges
10. `new_task()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Запуск через адаптер` --references--> `agent_brief()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как пополнить каталог` --references--> `revision()`  [INFERRED]
  docs/development.md → .agents/skills/jebiga/scripts/jebiga.py

## Import Cycles
- None detected.

## Communities (44 total, 9 thin omitted)

### Community 0 - "jebiga.py"
Cohesion: 0.10
Nodes (57): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+49 more)

### Community 1 - "Ledger"
Cohesion: 0.06
Nodes (31): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+23 more)

### Community 2 - "__init__.py"
Cohesion: 0.07
Nodes (29): before_brief(), before_result(), check_team_methods(), latest_methods(), manage_budget(), manage_staff(), candidate(), method_updates() (+21 more)

### Community 3 - "sys"
Cohesion: 0.13
Nodes (3): add_catalog(), build(), snapshot()

### Community 5 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 6 - "interview.py"
Cohesion: 0.14
Nodes (25): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+17 more)

### Community 7 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 8 - "runtime.py"
Cohesion: 0.20
Nodes (18): blocked(), describe(), discover(), dispatch(), invoke(), manage(), now(), output() (+10 more)

### Community 10 - "TestInterview"
Cohesion: 0.20
Nodes (13): Запись, Интервью JEBIGA, Как выбрать области проверки, Один ход, Последний вопрос каждой ветки, Согласование, answer(), ask() (+5 more)

### Community 11 - "build_release.py"
Cohesion: 0.18
Nodes (10): install(), module_payload(), payload(), archive(), build_adapter(), build_agent(), build_catalog(), build_core() (+2 more)

### Community 12 - "workspace.py"
Cohesion: 0.20
Nodes (16): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+8 more)

### Community 15 - "connections.py"
Cohesion: 0.28
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 18 - "profiles"
Cohesion: 0.05
Nodes (43): profiles(), field(), from_archive(), read(), from_folder(), load(), manifest(), read_file() (+35 more)

### Community 19 - "adapter_catalog.py"
Cohesion: 0.33
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 22 - "CHANGELOG.md"
Cohesion: 0.09
Nodes (34): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Основное архитектурное решение, Память проекта (+26 more)

### Community 23 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 25 - "context"
Cohesion: 0.14
Nodes (18): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, context(), JEBIGA Core 0.16.0, Выпуски ролей (+10 more)

### Community 26 - "Разработка JEBIGA"
Cohesion: 0.12
Nodes (17): Как выполнить задание, Как написать свой адаптер, Как настроить Grok для сотрудника, Как подключить среду, Как узнать, что доступно, Когда нужен ключ API, Среды исполнения и модели, local() (+9 more)

### Community 27 - "Работа с JEBIGA"
Cohesion: 0.14
Nodes (14): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как контролировать бюджет, Как начать и продолжить задачу, Как передать решение и проверить последствия, Как поручить проверку команде (+6 more)

### Community 28 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда разработки (+5 more)

### Community 29 - "JEBIGA-NNN"
Cohesion: 0.15
Nodes (12): JEBIGA-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Память и передача результатов (+4 more)

### Community 30 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 31 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 32 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 33 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 34 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 35 - "json"
Cohesion: 0.29
Nodes (3): handle(), api(), handle()

### Community 36 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 37 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 38 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 39 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 40 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 41 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 42 - "Как передать результат"
Cohesion: 0.50
Nodes (4): Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение

### Community 43 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

## Knowledge Gaps
- **29 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 276 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `Ledger`, `__init__.py`, `Как создать и подключить свой адаптер`, `JEBIGA`, `До переименования`, `Как передать результат`, `workspace.py`, `Разработка JEBIGA`, `Кадровая служба команды`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `main()` (e.g. with `open_task()` and `participants()`) actually correct?**
  _`main()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1004566210045662 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Should `Ledger` be split into smaller, more focused modules?**
  _Cohesion score 0.060240963855421686 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `jebiga.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._