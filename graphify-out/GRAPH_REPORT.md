# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1795 nodes · 5220 edges · 106 communities (86 shown, 20 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 299 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- checked
- TestReleases
- question
- publications.py
- pathlib
- __init__.py
- proof
- method_sources.py
- manage_staff
- teams.py
- governance.py
- _api.py
- json
- text
- test_knowledge.py
- practice.py
- connections.py
- TestJEBIGA
- TestRuntime
- knowledge.py
- workspace.py
- interview.py
- runtime.py
- editions.py
- build_release.py
- plan.py
- EmployeeTests
- ManagementTests
- TestWorkspace
- TestBudget
- TestQualification
- fact_checks.py
- digest
- portfolio.py
- amend
- techniques.py
- TestSelection
- commands
- AdapterTests
- TestPublications
- PackageTests
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- Как собрать документы проекта
- README.md
- Team
- TransportTests
- TestAuditRules
- context
- Кадровая служба команды
- method
- Работа с JEBIGA
- profiles
- Разработка JEBIGA
- Как работает JEBIGA
- extensions.md
- agent_brief
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- read_profile
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- new_task
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Как подключить свой модуль правил
- Методики интервью и проверка работы аналитика
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- adapter_catalog.py
- Справочник подключений JEBIGA
- Журнал изменений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- Как команда управляет проектом
- Методики кадровой службы
- team_catalog
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- Как принять результат
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- selection.py
- Независимый аудит проекта
- Как испытать независимого аудитора
- language_prompt.py
- Модуль управления
- InvalidLanguageCode

## God Nodes (most connected - your core abstractions)
1. `checked()` - 97 edges
2. `text()` - 60 edges
3. `TestReleases` - 54 edges
4. `digest()` - 52 edges
5. `profiles()` - 41 edges
6. `check_path()` - 37 edges
7. `agent_brief()` - 36 edges
8. `main()` - 36 edges
9. `method()` - 34 edges
10. `run()` - 33 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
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

## Communities (106 total, 20 thin omitted)

### Community 0 - "checked"
Cohesion: 0.17
Nodes (35): active_methods(), assign(), assignment_lock(), current_catalog(), execute(), extend_task(), install_pack(), install_team() (+27 more)

### Community 1 - "TestReleases"
Cohesion: 0.05
Nodes (16): run(), TestAudit, TestComposition, page(), proposal(), seed(), TestChanges, fetch() (+8 more)

### Community 2 - "question"
Cohesion: 0.06
Nodes (51): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Как выбрать кадровую методику, guide() (+43 more)

### Community 3 - "publications.py"
Cohesion: 0.09
Nodes (30): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+22 more)

### Community 4 - "pathlib"
Cohesion: 0.12
Nodes (3): add_catalog(), build(), snapshot()

### Community 5 - "__init__.py"
Cohesion: 0.15
Nodes (18): load(), before_brief(), before_result(), check_team_methods(), prepare_run(), prepare_team(), qualify(), registry() (+10 more)

### Community 6 - "proof"
Cohesion: 0.15
Nodes (5): proof(), Registry, failures(), Requirements, basis()

### Community 7 - "method_sources.py"
Cohesion: 0.12
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 8 - "manage_staff"
Cohesion: 0.14
Nodes (10): latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), match(), now(), permission() (+2 more)

### Community 9 - "teams.py"
Cohesion: 0.09
Nodes (26): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+18 more)

### Community 10 - "governance.py"
Cohesion: 0.14
Nodes (30): admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions(), positive() (+22 more)

### Community 11 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 12 - "json"
Cohesion: 0.14
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 13 - "text"
Cohesion: 0.14
Nodes (19): Расчёты и поручения, Directory, preview(), review_result(), text(), calculation(), calculations(), confirm() (+11 more)

### Community 14 - "test_knowledge.py"
Cohesion: 0.23
Nodes (3): main(), packages(), render()

### Community 15 - "practice.py"
Cohesion: 0.21
Nodes (14): check(), propose(), catalog(), check(), exact(), get(), grant(), link() (+6 more)

### Community 16 - "connections.py"
Cohesion: 0.30
Nodes (11): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+3 more)

### Community 18 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 19 - "knowledge.py"
Cohesion: 0.17
Nodes (25): Заявка и решение, append(), history(), accept(), brief(), exam(), examine(), pending() (+17 more)

### Community 20 - "workspace.py"
Cohesion: 0.10
Nodes (35): publish(), dependencies(), analyse(), Basis, commands(), database(), delivery(), entry() (+27 more)

### Community 21 - "interview.py"
Cohesion: 0.17
Nodes (19): assess(), diagram(), document_matches(), encode(), expert_admission(), main(), method(), method_context() (+11 more)

### Community 22 - "runtime.py"
Cohesion: 0.18
Nodes (19): Как добавить методологию, Как получить инструкцию, validate(), blocked(), describe(), discover(), dispatch(), invoke() (+11 more)

### Community 23 - "editions.py"
Cohesion: 0.12
Nodes (16): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Сборка, Согласование, Управление проектом, Что спрашивать у заказчика (+8 more)

### Community 24 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 25 - "plan.py"
Cohesion: 0.25
Nodes (15): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+7 more)

### Community 31 - "fact_checks.py"
Cohesion: 0.17
Nodes (16): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, attachments(), changed_files(), citation() (+8 more)

### Community 32 - "digest"
Cohesion: 0.15
Nodes (15): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+7 more)

### Community 33 - "portfolio.py"
Cohesion: 0.26
Nodes (9): alert(), assess(), assignments(), deliver(), impact(), project(), qualifications(), received() (+1 more)

### Community 34 - "amend"
Cohesion: 0.35
Nodes (13): required(), classify(), field(), add_areas(), amend(), apply(), assess_domain(), invalidate() (+5 more)

### Community 35 - "techniques.py"
Cohesion: 0.36
Nodes (8): catalog(), check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 37 - "commands"
Cohesion: 0.21
Nodes (12): commands(), commands(), commands(), commands(), commands(), result_options(), commands(), commands() (+4 more)

### Community 41 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 43 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 45 - "Как собрать документы проекта"
Cohesion: 0.11
Nodes (12): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+4 more)

### Community 46 - "README.md"
Cohesion: 0.17
Nodes (15): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Интервью, Источники методик JEBIGA, Кадровая служба, Управление, Как запустить (+7 more)

### Community 52 - "context"
Cohesion: 0.09
Nodes (27): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения (+19 more)

### Community 53 - "Кадровая служба команды"
Cohesion: 0.15
Nodes (13): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды, Как закрыть независимую проверку, Как поступить по результатам подбора, Как указать область поиска (+5 more)

### Community 54 - "method"
Cohesion: 0.08
Nodes (45): describe(), method(), audit, coordination, engineering, execution, finance, leadership (+37 more)

### Community 55 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 56 - "profiles"
Cohesion: 0.07
Nodes (27): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+19 more)

### Community 57 - "Разработка JEBIGA"
Cohesion: 0.11
Nodes (18): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить сотрудников, Что поручить в чате, Как выбрать методику, affected() (+10 more)

### Community 58 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 59 - "extensions.md"
Cohesion: 0.12
Nodes (15): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, Если основной чат работает в Claude или Codex, Как выполнить задание (+7 more)

### Community 60 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+13 more)

### Community 61 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 62 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 63 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 64 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.10
Nodes (18): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+10 more)

### Community 65 - "new_task"
Cohesion: 0.18
Nodes (14): add_roles(), catalog(), check_conflicts(), describe(), extension_catalog(), include_extensions(), local_profiles(), new_task() (+6 more)

### Community 66 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 67 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 68 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.40
Nodes (5): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ

### Community 69 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 70 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 71 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 72 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 73 - "Как подключить свой модуль правил"
Cohesion: 0.14
Nodes (12): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи (+4 more)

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

### Community 78 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 79 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 80 - "Журнал изменений JEBIGA"
Cohesion: 0.50
Nodes (4): 2026-12-21, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 81 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 82 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 83 - "Методики кадровой службы"
Cohesion: 0.33
Nodes (6): Если в команде появятся люди, Если рекомендации расходятся, Как служба использует источники, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 84 - "team_catalog"
Cohesion: 0.24
Nodes (9): Протокол адаптера, Как проверить несколько проектов, git(), index(), team_catalog(), local(), read(), register() (+1 more)

### Community 85 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 86 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 87 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 88 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 89 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 90 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 91 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 92 - "Как принять результат"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 93 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 94 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 95 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 96 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 97 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 98 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 99 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), search()

### Community 101 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 102 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 104 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 520 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `question`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Как подключить свой модуль правил`, `context`, `Кадровая служба команды`, `Работа с JEBIGA`, `editions.py`, `Разработка JEBIGA`, `extensions.md`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.05222286934575811 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `question`, `publications.py`, `__init__.py`, `proof`, `manage_staff`, `teams.py`, `governance.py`, `text`, `connections.py`, `knowledge.py`, `workspace.py`, `runtime.py`, `editions.py`, `plan.py`, `digest`, `portfolio.py`, `agent_brief`, `new_task`, `adapter_catalog.py`, `team_catalog`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.055364905056051246 - nodes in this community are weakly interconnected._
- **Why does `reviewed()` connect `json` to `TestReleases`, `pathlib`, `TestRuntime`, `EmployeeTests`, `TestWorkspace`, `TestBudget`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._