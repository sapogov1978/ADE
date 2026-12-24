# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1758 nodes · 5139 edges · 100 communities (82 shown, 18 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 291 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- knowledge.py
- Roster
- checked
- teams.py
- question
- amount
- Registry
- json
- pathlib
- _api.py
- re
- workspace.py
- governance.py
- TestJEBIGA
- TestRuntime
- text
- EmployeeTests
- runtime.py
- hashlib
- monitor.py
- ManagementTests
- TestWorkspace
- audit.py
- interview.py
- TestBudget
- TestQualification
- README.md
- fact_checks.py
- context
- techniques.py
- TestSelection
- AdapterTests
- TestPublications
- connections.py
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- qualification.py
- Как подключить свой модуль правил
- TransportTests
- __init__.py
- TestAuditRules
- digest
- build_release.py
- Как собрать документы проекта
- Работа с JEBIGA
- method
- profiles
- Кадровая служба команды
- Как работает JEBIGA
- extensions.md
- Память проекта, зависимости и сообщения
- agent_brief
- publications.py
- read_profile
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- main
- Сотрудники проекта и назначения в команду
- Управление проектом
- Бюджет проекта
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- check_methods.py
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- language_prompt.py
- Справочник подключений JEBIGA
- Журнал изменений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- ollama.py
- Как команда управляет проектом
- Модуль управления
- revision
- Team
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- 0013-methodologies.md
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- analyst-guide.md
- Как испытать независимого аудитора

## God Nodes (most connected - your core abstractions)
1. `checked()` - 96 edges
2. `text()` - 60 edges
3. `TestReleases` - 53 edges
4. `digest()` - 52 edges
5. `profiles()` - 41 edges
6. `check_path()` - 37 edges
7. `agent_brief()` - 36 edges
8. `main()` - 36 edges
9. `run()` - 33 edges
10. `proof()` - 33 edges

## Surprising Connections (you probably didn't know these)
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Формат архива` --references--> `api()`  [INFERRED]
  docs/policy-module.md → adapters/ollama.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (100 total, 18 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.06
Nodes (21): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, run(), TestAudit (+13 more)

### Community 1 - "knowledge.py"
Cohesion: 0.18
Nodes (26): Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Что поручить в чате, Заявка и решение, accept(), brief() (+18 more)

### Community 2 - "Roster"
Cohesion: 0.11
Nodes (8): examine(), alternative(), combinations(), match(), now(), permission(), Roster, same_method()

### Community 3 - "checked"
Cohesion: 0.16
Nodes (36): active_methods(), add_roles(), assign(), check_conflicts(), current_catalog(), extend_task(), extension_catalog(), include_extensions() (+28 more)

### Community 4 - "teams.py"
Cohesion: 0.09
Nodes (25): validate(), build(), assign(), include(), commands(), listing(), manifest(), source() (+17 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (37): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью (+29 more)

### Community 6 - "amount"
Cohesion: 0.19
Nodes (6): amount(), display(), forecast(), Ledger, quantities(), search()

### Community 7 - "Registry"
Cohesion: 0.15
Nodes (3): Registry, failures(), Requirements

### Community 8 - "json"
Cohesion: 0.12
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 9 - "pathlib"
Cohesion: 0.12
Nodes (3): add_catalog(), build(), snapshot()

### Community 10 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 11 - "re"
Cohesion: 0.16
Nodes (18): assess(), preview(), propose(), review_result(), calculation(), calculations(), confirm(), directive() (+10 more)

### Community 12 - "workspace.py"
Cohesion: 0.10
Nodes (34): publish(), analyse(), Basis, commands(), database(), delivery(), entry(), graph() (+26 more)

### Community 13 - "governance.py"
Cohesion: 0.15
Nodes (28): current(), gate(), admission(), binding(), doc_task_keys(), experiment(), order(), portfolio() (+20 more)

### Community 15 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 16 - "text"
Cohesion: 0.20
Nodes (20): Подготовьте смету, assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+12 more)

### Community 18 - "runtime.py"
Cohesion: 0.16
Nodes (20): Как добавить методологию, Как получить инструкцию, commands(), blocked(), commands(), describe(), discover(), dispatch() (+12 more)

### Community 19 - "hashlib"
Cohesion: 0.24
Nodes (11): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), method(), method_context(), method_file() (+3 more)

### Community 20 - "monitor.py"
Cohesion: 0.07
Nodes (14): Document, download(), Redirect, Document, fetch(), fingerprint(), main(), NoRedirect (+6 more)

### Community 23 - "audit.py"
Cohesion: 0.29
Nodes (8): check_report(), decide(), finish(), materials(), prepare(), reviews(), run(), start()

### Community 24 - "interview.py"
Cohesion: 0.19
Nodes (22): Как проверить сотрудников, required(), classify(), field(), add_areas(), affected(), amend(), apply() (+14 more)

### Community 27 - "README.md"
Cohesion: 0.25
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 28 - "fact_checks.py"
Cohesion: 0.13
Nodes (18): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, attachments(), changed_files(), citation() (+10 more)

### Community 29 - "context"
Cohesion: 0.08
Nodes (29): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+21 more)

### Community 30 - "techniques.py"
Cohesion: 0.33
Nodes (9): main(), catalog(), check(), focus_keys(), known(), read(), recommend(), text() (+1 more)

### Community 34 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 35 - "Разработка JEBIGA"
Cohesion: 0.09
Nodes (14): Что спрашивать у заказчика, Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик (+6 more)

### Community 36 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 38 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 41 - "qualification.py"
Cohesion: 0.10
Nodes (26): commands(), commands(), commands(), commands(), profiles(), commands(), result_options(), commands() (+18 more)

### Community 42 - "Как подключить свой модуль правил"
Cohesion: 0.22
Nodes (9): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи, Проверка в отдельном проекте, Управление исполнением (+1 more)

### Community 44 - "__init__.py"
Cohesion: 0.11
Nodes (28): api(), load(), run(), Directory, before_brief(), before_result(), check_team_methods(), dispatch() (+20 more)

### Community 47 - "digest"
Cohesion: 0.11
Nodes (27): Расчёты и поручения, Как включить сверку, append(), apply(), check(), encode(), fields(), guide() (+19 more)

### Community 48 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 49 - "Как собрать документы проекта"
Cohesion: 0.20
Nodes (10): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+2 more)

### Community 50 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 51 - "method"
Cohesion: 0.10
Nodes (38): describe(), method(), audit, coordination, engineering, execution, finance, leadership (+30 more)

### Community 52 - "profiles"
Cohesion: 0.07
Nodes (31): catalog(), describe(), profiles(), read_profile(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist (+23 more)

### Community 53 - "Кадровая служба команды"
Cohesion: 0.15
Nodes (13): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды, Как закрыть независимую проверку, Как поступить по результатам подбора, Как указать область поиска (+5 more)

### Community 54 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 55 - "extensions.md"
Cohesion: 0.12
Nodes (15): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, Если основной чат работает в Claude или Codex, Как выполнить задание (+7 more)

### Community 56 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 57 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 58 - "publications.py"
Cohesion: 0.25
Nodes (16): block_html(), budget_html(), cards(), cashflow_html(), chapter_html(), e(), percentage(), period_chart() (+8 more)

### Community 59 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 60 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 61 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 62 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 63 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 64 - "main"
Cohesion: 0.24
Nodes (9): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), project_language(), set_language(), show_context() (+1 more)

### Community 65 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 66 - "Управление проектом"
Cohesion: 0.29
Nodes (7): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Сборка, Согласование, Управление проектом

### Community 67 - "Бюджет проекта"
Cohesion: 0.29
Nodes (7): Бюджет проекта, Действия при дефиците, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 68 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 69 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 70 - "check_methods.py"
Cohesion: 0.53
Nodes (3): main(), packages(), render()

### Community 71 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 72 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 73 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 74 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 75 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 76 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 77 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 79 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 80 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 81 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 83 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 84 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 85 - "revision"
Cohesion: 0.18
Nodes (13): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, git(), install_team(), revision() (+5 more)

### Community 87 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 88 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.13
Nodes (13): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение, ADR-0011. Сборка команды под задачу, Причина, Проверка (+5 more)

### Community 89 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 90 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 91 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 92 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 93 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 94 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 97 - "0013-methodologies.md"
Cohesion: 0.40
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 98 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 99 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 100 - "analyst-guide.md"
Cohesion: 0.20
Nodes (6): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Интервью, Источники методик JEBIGA, Управление

### Community 102 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 507 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `knowledge.py`, `Roster`, `teams.py`, `question`, `amount`, `re`, `workspace.py`, `governance.py`, `text`, `runtime.py`, `monitor.py`, `connections.py`, `qualification.py`, `__init__.py`, `digest`, `agent_brief`, `publications.py`, `main`, `revision`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.05512308015989901 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `knowledge.py` to `TestReleases`, `Управление проектом`, `Разработка JEBIGA`, `question`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Как подключить свой модуль правил`, `digest`, `Работа с JEBIGA`, `Кадровая служба команды`, `extensions.md`, `Память проекта, зависимости и сообщения`, `context`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `Roster` be split into smaller, more focused modules?**
  _Cohesion score 0.10695187165775401 - nodes in this community are weakly interconnected._
- **Why does `reviewed()` connect `json` to `TestReleases`, `pathlib`, `TestRuntime`, `EmployeeTests`, `TestWorkspace`, `TestBudget`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._