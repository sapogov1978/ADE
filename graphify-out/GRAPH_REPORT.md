# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 959 nodes · 2578 edges · 45 communities (34 shown, 11 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 125 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- connections.py
- jebiga.py
- sys
- __init__.py
- Ledger
- TestReleases
- interview.py
- _api.py
- TestInterview
- TestJEBIGA
- TestRuntime
- workspace.py
- EmployeeTests
- TestWorkspace
- TestBudget
- TestQualification
- AdapterTests
- ProviderTests
- interface
- TransportTests
- CHANGELOG.md
- adapter_catalog.py
- runtime.py
- context
- Работа с JEBIGA
- json
- qualification.py
- profiles
- JEBIGA-NNN
- Как работает JEBIGA
- Как создать и подключить свой адаптер
- Разработка JEBIGA
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- JEBIGA-NNN
- ADR-0005. Границы Core, общая память и обмен данными
- JEBIGA
- До переименования
- Как подключить свой модуль правил
- shutil

## God Nodes (most connected - your core abstractions)
1. `checked()` - 63 edges
2. `TestReleases` - 40 edges
3. `main()` - 36 edges
4. `profiles()` - 36 edges
5. `check_path()` - 36 edges
6. `Ledger` - 25 edges
7. `TestJEBIGA` - 24 edges
8. `Roster` - 23 edges
9. `agent_brief()` - 22 edges
10. `new_task()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как потребовать согласование перед выдачей задания` --references--> `database()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py
- `Запуск через адаптер` --references--> `agent_brief()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/jebiga.py

## Import Cycles
- None detected.

## Communities (45 total, 11 thin omitted)

### Community 0 - "connections.py"
Cohesion: 0.28
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 1 - "jebiga.py"
Cohesion: 0.10
Nodes (57): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+49 more)

### Community 3 - "__init__.py"
Cohesion: 0.07
Nodes (30): commands(), commands(), Directory, before_brief(), before_result(), check_team_methods(), commands(), latest_methods() (+22 more)

### Community 4 - "Ledger"
Cohesion: 0.07
Nodes (23): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+15 more)

### Community 6 - "interview.py"
Cohesion: 0.12
Nodes (30): core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., add_areas(), affected(), amend() (+22 more)

### Community 7 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 8 - "TestInterview"
Cohesion: 0.15
Nodes (18): Замечания и повторное согласование, Запись, Интервью JEBIGA, Как выбрать области проверки, Один ход, Передача, Последний вопрос каждой ветки, Согласование (+10 more)

### Community 10 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 11 - "workspace.py"
Cohesion: 0.23
Nodes (16): analyse(), commands(), database(), entry(), graph(), identifier(), latest(), memory() (+8 more)

### Community 18 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 20 - "CHANGELOG.md"
Cohesion: 0.06
Nodes (52): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, 1. Опишите задание, 2. Проведите проверку (+44 more)

### Community 21 - "adapter_catalog.py"
Cohesion: 0.27
Nodes (9): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands() (+1 more)

### Community 22 - "runtime.py"
Cohesion: 0.20
Nodes (18): blocked(), describe(), discover(), dispatch(), invoke(), manage(), now(), output() (+10 more)

### Community 24 - "context"
Cohesion: 0.11
Nodes (23): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения (+15 more)

### Community 25 - "Работа с JEBIGA"
Cohesion: 0.09
Nodes (22): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как добавить методику, Как контролировать бюджет, Как назначить экспертизу (+14 more)

### Community 26 - "json"
Cohesion: 0.17
Nodes (11): api(), handle(), install(), module_payload(), payload(), archive(), build_agent(), build_catalog() (+3 more)

### Community 27 - "qualification.py"
Cohesion: 0.24
Nodes (4): levels(), read_definition(), strings(), add_catalog()

### Community 28 - "profiles"
Cohesion: 0.05
Nodes (44): profiles(), validate_team(), field(), from_archive(), read(), from_folder(), load(), manifest() (+36 more)

### Community 29 - "JEBIGA-NNN"
Cohesion: 0.14
Nodes (13): JEBIGA-NNN, Допуски к заданиям, Интервью и решения пользователя, Исходный запрос, Итог, Команда, Критерии приёмки, Описание проблемы (+5 more)

### Community 30 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда разработки (+5 more)

### Community 31 - "Как создать и подключить свой адаптер"
Cohesion: 0.20
Nodes (10): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+2 more)

### Community 32 - "Разработка JEBIGA"
Cohesion: 0.20
Nodes (10): local(), register(), Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности (+2 more)

### Community 34 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 35 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 36 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 37 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 38 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 39 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 40 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 41 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 42 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 43 - "JEBIGA"
Cohesion: 0.40
Nodes (5): JEBIGA, Выбор команды, Выбор подключения, Первый вопрос и язык заказчика, Свой адаптер

### Community 44 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 45 - "Как подключить свой модуль правил"
Cohesion: 0.40
Nodes (5): Интерфейс 1, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Проверка в отдельном проекте, Формат архива

## Knowledge Gaps
- **29 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 296 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `__init__.py`, `Кадровая служба команды`, `Ledger`, `JEBIGA`, `workspace.py`, `До переименования`, `Как создать и подключить свой адаптер`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `main()` (e.g. with `open_task()` and `participants()`) actually correct?**
  _`main()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10172143974960876 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `sys`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Should `sys` be split into smaller, more focused modules?**
  _Cohesion score 0.14444444444444443 - nodes in this community are weakly interconnected._
- **Why does `revision()` connect `jebiga.py` to `Разработка JEBIGA`, `Работа с JEBIGA`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._