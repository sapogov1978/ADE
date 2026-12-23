# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1070 nodes · 2932 edges · 45 communities (37 shown, 8 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 159 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- teams.py
- jebiga.py
- connections.py
- __init__.py
- interview.py
- TestReleases
- question
- sys
- CHANGELOG.md
- pathlib
- TestJEBIGA
- TestRuntime
- workspace.py
- EmployeeTests
- TestWorkspace
- TestBudget
- TestQualification
- Работа с JEBIGA
- AdapterTests
- ProviderTests
- subprocess
- interface
- context
- JEBIGA-NNN
- TransportTests
- json
- Как работает JEBIGA
- runtime.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Бюджет проекта
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- profiles
- JEBIGA-NNN
- Как проверить квалификацию исполнителя
- Справочник подключений JEBIGA
- ADR-0005. Границы Core, общая память и обмен данными
- JEBIGA
- До переименования
- Разработка JEBIGA

## God Nodes (most connected - your core abstractions)
1. `checked()` - 67 edges
2. `TestReleases` - 42 edges
3. `profiles()` - 37 edges
4. `main()` - 36 edges
5. `check_path()` - 36 edges
6. `Ledger` - 25 edges
7. `TestJEBIGA` - 24 edges
8. `Roster` - 23 edges
9. `agent_brief()` - 23 edges
10. `context()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  teams/development/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как потребовать согласование перед выдачей задания` --references--> `database()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  teams/development/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py

## Import Cycles
- None detected.

## Communities (45 total, 8 thin omitted)

### Community 0 - "teams.py"
Cohesion: 0.05
Nodes (43): check_report(), commands(), current(), decide(), finish(), gate(), materials(), prepare() (+35 more)

### Community 1 - "jebiga.py"
Cohesion: 0.10
Nodes (57): active_methods(), add_roles(), agent_brief(), assign(), assignment_lock(), catalog(), check_conflicts(), current_catalog() (+49 more)

### Community 2 - "connections.py"
Cohesion: 0.17
Nodes (22): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+14 more)

### Community 3 - "__init__.py"
Cohesion: 0.06
Nodes (33): load(), Directory, before_brief(), before_result(), check_team_methods(), latest_methods(), manage_budget(), manage_staff() (+25 more)

### Community 4 - "interview.py"
Cohesion: 0.08
Nodes (51): required(), core, game — Нужно придумать, проверить или изменить игровой процесс., integration — Нужно согласовать обмен данными между системами., process — Нужно изменить порядок работы людей или подразделений., research — Нужно получить доказательства для выбора или проверки гипотезы., Выделите время и назначьте проверку, Подготовьте документ (+43 more)

### Community 5 - "TestReleases"
Cohesion: 0.13
Nodes (4): TestAudit, next_version(), TestReleases, commands()

### Community 6 - "question"
Cohesion: 0.10
Nodes (30): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+22 more)

### Community 7 - "sys"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 8 - "CHANGELOG.md"
Cohesion: 0.06
Nodes (53): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск (+45 more)

### Community 9 - "pathlib"
Cohesion: 0.10
Nodes (4): TestAuditRules, add_catalog(), build(), snapshot()

### Community 11 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 12 - "workspace.py"
Cohesion: 0.23
Nodes (16): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+8 more)

### Community 17 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (25): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+17 more)

### Community 20 - "subprocess"
Cohesion: 0.24
Nodes (3): handle(), handle(), settings()

### Community 21 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 22 - "context"
Cohesion: 0.11
Nodes (22): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Модуль управления, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения (+14 more)

### Community 23 - "JEBIGA-NNN"
Cohesion: 0.12
Nodes (16): JEBIGA-NNN, Допуски к заданиям, Интервью и решения пользователя, Исследования и корректировки, Исходный запрос, Итог, Команда, Критерии приёмки (+8 more)

### Community 25 - "json"
Cohesion: 0.15
Nodes (12): api(), handle(), install(), module_payload(), payload(), archive(), build_adapter(), build_agent() (+4 more)

### Community 26 - "Как работает JEBIGA"
Cohesion: 0.15
Nodes (13): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда разработки (+5 more)

### Community 27 - "runtime.py"
Cohesion: 0.17
Nodes (16): commands(), get_key(), blocked(), commands(), describe(), dispatch(), invoke(), now() (+8 more)

### Community 28 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 29 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 30 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 31 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 32 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 33 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 34 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 35 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 36 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 37 - "profiles"
Cohesion: 0.06
Nodes (36): profiles(), state_transitions, stock_reservation, jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer (+28 more)

### Community 38 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 39 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 40 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 41 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 42 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 43 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 44 - "Разработка JEBIGA"
Cohesion: 0.18
Nodes (11): Протокол адаптера, local(), register(), Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов (+3 more)

## Knowledge Gaps
- **30 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+25 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 327 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `method()` connect `interview.py` to `json`, `question`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `checked()` (e.g. with `Проверьте утверждение` and `Черновик`) actually correct?**
  _`checked()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _30 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `teams.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05121293800539083 - nodes in this community are weakly interconnected._
- **Why does `Проверка полноты интервью по предметным областям` connect `question` to `CHANGELOG.md`, `interview.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `main()` (e.g. with `open_task()` and `participants()`) actually correct?**
  _`main()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09774157719363198 - nodes in this community are weakly interconnected._