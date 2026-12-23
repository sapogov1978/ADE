# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1508 nodes · 4286 edges · 90 communities (76 shown, 14 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 203 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- method_sources.py
- checked
- __init__.py
- TestReleases
- question
- publications.py
- teams.py
- json
- method
- _api.py
- Registry
- connections.py
- plan.py
- runtime.py
- TestJEBIGA
- TestRuntime
- workspace.py
- re
- EmployeeTests
- governance.py
- TestWorkspace
- qualification.py
- ManagementTests
- audit.py
- TestBudget
- TestQualification
- usage.md
- AdapterTests
- TestPublications
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- TransportTests
- Roster
- Работа с JEBIGA
- fact_checks.py
- build_release.py
- context
- interview.py
- amend
- Справочник подключений JEBIGA
- Как работает JEBIGA
- Методологии
- Управление проектом
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Кадровая служба команды
- techniques.py
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как подключить свой модуль правил
- team_catalog
- Сотрудники проекта и назначения в команду
- profiles
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Разработка JEBIGA
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- agent_brief
- Методики интервью и проверка работы аналитика
- Учебный пример. Как сократить очередь на выставку
- ollama.py
- JEBIGA-NNN
- runtime.md
- Как проверить квалификацию исполнителя
- jebiga.py
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0017. Актуальность решений и границы вопросов заказчику
- Как команда управляет проектом
- Team
- До переименования
- main
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- read_profile
- Проверка фактов и повторное интервью
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- README.md
- manage_staff
- Как испытать независимого аудитора
- Независимый аудит проекта

## God Nodes (most connected - your core abstractions)
1. `checked()` - 82 edges
2. `TestReleases` - 50 edges
3. `text()` - 50 edges
4. `profiles()` - 39 edges
5. `check_path()` - 37 edges
6. `agent_brief()` - 36 edges
7. `main()` - 36 edges
8. `run()` - 31 edges
9. `digest()` - 29 edges
10. `proof()` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  components/interview/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Разделите высказывание на части` --references--> `basis()`  [INFERRED]
  components/interview/methods/interview/fact_checking.md → .agents/skills/jebiga/scripts/workspace.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (90 total, 14 thin omitted)

### Community 0 - "method_sources.py"
Cohesion: 0.11
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 1 - "checked"
Cohesion: 0.21
Nodes (23): active_methods(), assign(), current_catalog(), extend_task(), install_pack(), installed_entries(), latest_version(), legacy_context() (+15 more)

### Community 2 - "__init__.py"
Cohesion: 0.17
Nodes (18): load(), before_brief(), before_result(), dispatch(), manage_budget(), prepare_run(), qualify(), registry() (+10 more)

### Community 3 - "TestReleases"
Cohesion: 0.09
Nodes (6): TestAudit, TestComposition, next_version(), TestReleases, commands(), verify()

### Community 4 - "question"
Cohesion: 0.08
Nodes (35): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+27 more)

### Community 5 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 6 - "teams.py"
Cohesion: 0.09
Nodes (25): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+17 more)

### Community 7 - "json"
Cohesion: 0.09
Nodes (8): handle(), handle(), settings(), reviewed(), TestAuditRules, add_catalog(), build(), snapshot()

### Community 8 - "method"
Cohesion: 0.11
Nodes (32): describe(), method(), audit, coordination, engineering, execution, leadership, management_methods (+24 more)

### Community 9 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 10 - "Registry"
Cohesion: 0.17
Nodes (3): Registry, failures(), Requirements

### Community 11 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 12 - "plan.py"
Cohesion: 0.23
Nodes (18): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+10 more)

### Community 13 - "runtime.py"
Cohesion: 0.17
Nodes (20): commands(), blocked(), commands(), describe(), discover(), dispatch(), invoke(), manage() (+12 more)

### Community 15 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 16 - "workspace.py"
Cohesion: 0.08
Nodes (39): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+31 more)

### Community 17 - "re"
Cohesion: 0.19
Nodes (20): experiment(), assess(), preview(), propose(), run(), review_result(), text(), calculation() (+12 more)

### Community 19 - "governance.py"
Cohesion: 0.15
Nodes (24): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+16 more)

### Community 20 - "TestWorkspace"
Cohesion: 0.12
Nodes (17): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+9 more)

### Community 21 - "qualification.py"
Cohesion: 0.15
Nodes (10): commands(), commands(), commands(), commands(), commands(), result_options(), commands(), commands() (+2 more)

### Community 23 - "audit.py"
Cohesion: 0.29
Nodes (10): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+2 more)

### Community 29 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 31 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 36 - "Roster"
Cohesion: 0.15
Nodes (5): commands(), now(), permission(), Roster, same_method()

### Community 37 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 38 - "fact_checks.py"
Cohesion: 0.24
Nodes (11): attachments(), changed_files(), citation(), inline(), replace(), local_digest(), plain(), render() (+3 more)

### Community 39 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 40 - "context"
Cohesion: 0.11
Nodes (23): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления (+15 more)

### Community 41 - "interview.py"
Cohesion: 0.20
Nodes (15): assess(), diagram(), document_matches(), encode(), expert_admission(), main(), method(), method_file() (+7 more)

### Community 42 - "amend"
Cohesion: 0.31
Nodes (13): required(), classify(), field(), add_areas(), affected(), amend(), apply(), assess_domain() (+5 more)

### Community 43 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 44 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 45 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 46 - "Управление проектом"
Cohesion: 0.20
Nodes (10): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка улучшений, Расчёты и поручения, Сборка, Согласование (+2 more)

### Community 47 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 48 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 49 - "techniques.py"
Cohesion: 0.36
Nodes (8): catalog(), check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 50 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 51 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 52 - "Как подключить свой модуль правил"
Cohesion: 0.22
Nodes (9): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+1 more)

### Community 53 - "team_catalog"
Cohesion: 0.25
Nodes (10): Протокол адаптера, git(), install_team(), register_team(), revision(), team_catalog(), local(), read() (+2 more)

### Community 54 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 55 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 56 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 57 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 58 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 59 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 60 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 61 - "agent_brief"
Cohesion: 0.24
Nodes (20): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+12 more)

### Community 62 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 63 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 64 - "ollama.py"
Cohesion: 0.40
Nodes (3): api(), handle(), Формат архива

### Community 65 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 66 - "runtime.md"
Cohesion: 0.11
Nodes (15): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, Если основной чат работает в Claude или Codex, Как выполнить задание (+7 more)

### Community 67 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 68 - "jebiga.py"
Cohesion: 0.21
Nodes (15): catalog(), check_conflicts(), describe(), extension_catalog(), include_extensions(), index(), local_profiles(), method_for() (+7 more)

### Community 69 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 70 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 71 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 73 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 74 - "main"
Cohesion: 0.14
Nodes (14): add_roles(), assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), participants(), project_language() (+6 more)

### Community 75 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 76 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 77 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 78 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 79 - "Проверка фактов и повторное интервью"
Cohesion: 0.18
Nodes (11): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью (+3 more)

### Community 80 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 81 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 82 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 83 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 84 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 85 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 86 - "README.md"
Cohesion: 0.13
Nodes (11): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата (+3 more)

### Community 87 - "manage_staff"
Cohesion: 0.35
Nodes (7): Directory, check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff()

### Community 88 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 89 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 456 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `__init__.py`, `question`, `publications.py`, `teams.py`, `connections.py`, `plan.py`, `runtime.py`, `workspace.py`, `re`, `governance.py`, `qualification.py`, `audit.py`, `Roster`, `Управление проектом`, `team_catalog`, `agent_brief`, `jebiga.py`, `main`, `Проверка фактов и повторное интервью`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `method_sources.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1076923076923077 - nodes in this community are weakly interconnected._
- **Why does `revision()` connect `team_catalog` to `checked`, `jebiga.py`, `question`, `Работа с JEBIGA`, `main`, `Проверка фактов и повторное интервью`, `Независимый аудит проекта`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.09325396825396826 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `checked`, `jebiga.py`, `method`, `main`, `agent_brief`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._