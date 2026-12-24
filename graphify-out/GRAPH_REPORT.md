# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1790 nodes · 5207 edges · 101 communities (82 shown, 19 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 294 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Roster
- jebiga.py
- TestReleases
- question
- publications.py
- pathlib
- governance.py
- Registry
- relative
- _api.py
- json
- run
- workspace.py
- README.md
- text
- monitor.py
- TestJEBIGA
- TestRuntime
- connections.py
- plan.py
- profiles
- build_release.py
- EmployeeTests
- ManagementTests
- portfolio.py
- Как собрать документы проекта
- TestBudget
- TestWorkspace
- checked
- agent_brief
- snapshot
- TestQualification
- digest
- __init__.py
- describe
- TestSelection
- AdapterTests
- TestPublications
- editions.py
- method
- interview_benchmark.py
- interview.py
- ProviderTests
- StaffMethods
- interface
- TestBuildRelease
- build
- Team
- TransportTests
- Работа с JEBIGA
- context
- Разработка JEBIGA
- extensions.md
- Сотрудники проекта и назначения в команду
- brief
- Как работает JEBIGA
- Как подключить свой модуль правил
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- manage_staff
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Управление проектом
- Работа с репозиторием JEBIGA
- Методики интервью и проверка работы аналитика
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- execution.py
- interview.md
- ADR-0001. Независимость JEBIGA Core от состава команды
- template
- Как команда управляет проектом
- Как собрать команду под задачу
- До переименования
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- Как команда обновляет методики
- ADR-0021. Подбор сотрудников для связанных работ
- Методики кадровой службы
- Память проекта, зависимости и сообщения
- language_prompt.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- management_practice
- InvalidLanguageCode
- Как испытать независимого аудитора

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
10. `proof()` - 33 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Интервью прежних версий` --references--> `history()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/policy/editions.py
- `Два способа выдачи` --references--> `brief()`  [INFERRED]
  docs/adr/0006-runtime-adapters.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Как добавить экспертизу` --references--> `brief()`  [INFERRED]
  docs/development.md → .agents/skills/jebiga/scripts/policy/knowledge.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (101 total, 19 thin omitted)

### Community 0 - "Roster"
Cohesion: 0.15
Nodes (6): method_updates(), examine(), now(), permission(), Roster, same_method()

### Community 1 - "jebiga.py"
Cohesion: 0.16
Nodes (31): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), git(), include_extensions() (+23 more)

### Community 2 - "TestReleases"
Cohesion: 0.06
Nodes (14): run(), TestAudit, TestComposition, page(), proposal(), seed(), TestChanges, fetch() (+6 more)

### Community 3 - "question"
Cohesion: 0.06
Nodes (48): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, 1. Определите, что проверить, 2. Запросите подбор (+40 more)

### Community 4 - "publications.py"
Cohesion: 0.09
Nodes (31): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+23 more)

### Community 5 - "pathlib"
Cohesion: 0.11
Nodes (4): invoke(), add_catalog(), build(), snapshot()

### Community 6 - "governance.py"
Cohesion: 0.22
Nodes (21): portfolio(), positions(), active(), assess(), catalog(), check_basis(), current(), descriptions() (+13 more)

### Community 7 - "Registry"
Cohesion: 0.12
Nodes (7): Registry, failures(), Requirements, visit(), profile(), require_available(), basis()

### Community 8 - "relative"
Cohesion: 0.36
Nodes (9): validate(), validate(), validate_team(), field(), from_archive(), read(), load(), manifest() (+1 more)

### Community 9 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 10 - "json"
Cohesion: 0.12
Nodes (6): handle(), handle(), settings(), method_report(), reviewed(), TestAuditRules

### Community 11 - "run"
Cohesion: 0.23
Nodes (21): Если основание изменилось, append(), history(), accept(), exam(), pending(), process(), run() (+13 more)

### Community 12 - "workspace.py"
Cohesion: 0.09
Nodes (35): publish(), dependencies(), analyse(), Basis, commands(), database(), delivery(), entry() (+27 more)

### Community 13 - "README.md"
Cohesion: 0.20
Nodes (11): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата (+3 more)

### Community 14 - "text"
Cohesion: 0.17
Nodes (18): Расчёты и поручения, preview(), review_result(), text(), calculation(), calculations(), confirm(), directive() (+10 more)

### Community 15 - "monitor.py"
Cohesion: 0.07
Nodes (16): changes(), excerpt(), Document, fetch(), fingerprint(), main(), NoRedirect, refresh() (+8 more)

### Community 17 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 18 - "connections.py"
Cohesion: 0.08
Nodes (40): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA, Как закрыть независимую проверку, Как поступить по результатам подбора (+32 more)

### Community 19 - "plan.py"
Cohesion: 0.22
Nodes (18): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+10 more)

### Community 20 - "profiles"
Cohesion: 0.07
Nodes (27): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+19 more)

### Community 21 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 24 - "portfolio.py"
Cohesion: 0.13
Nodes (12): alert(), assignments(), deliver(), impact(), project(), qualifications(), received(), summary() (+4 more)

### Community 25 - "Как собрать документы проекта"
Cohesion: 0.11
Nodes (12): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+4 more)

### Community 28 - "checked"
Cohesion: 0.18
Nodes (22): active_methods(), add_roles(), assign(), assignment_lock(), execute(), language_tag(), legacy_context(), load_policy() (+14 more)

### Community 29 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+13 more)

### Community 30 - "snapshot"
Cohesion: 0.27
Nodes (14): load(), before_brief(), before_result(), prepare_run(), qualify(), registry(), require_handoff(), requires_work() (+6 more)

### Community 32 - "digest"
Cohesion: 0.19
Nodes (18): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+10 more)

### Community 33 - "__init__.py"
Cohesion: 0.08
Nodes (21): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), catalog() (+13 more)

### Community 34 - "describe"
Cohesion: 0.13
Nodes (21): describe(), audit, coordination, engineering, execution, finance, marketing, methodology (+13 more)

### Community 39 - "editions.py"
Cohesion: 0.15
Nodes (15): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, apply(), check(), encode() (+7 more)

### Community 40 - "method"
Cohesion: 0.19
Nodes (20): method(), management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+12 more)

### Community 41 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 42 - "interview.py"
Cohesion: 0.05
Nodes (78): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию (+70 more)

### Community 45 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 47 - "build"
Cohesion: 0.25
Nodes (9): build(), assign(), include(), listing(), manifest(), run(), source(), read() (+1 more)

### Community 50 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 52 - "context"
Cohesion: 0.11
Nodes (22): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления (+14 more)

### Community 53 - "Разработка JEBIGA"
Cohesion: 0.09
Nodes (13): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Как пополнить каталог, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик (+5 more)

### Community 54 - "extensions.md"
Cohesion: 0.26
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 55 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 56 - "brief"
Cohesion: 0.10
Nodes (22): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение (+14 more)

### Community 57 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 58 - "Как подключить свой модуль правил"
Cohesion: 0.14
Nodes (12): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи (+4 more)

### Community 59 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 60 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 61 - "manage_staff"
Cohesion: 0.21
Nodes (10): Directory, check_team_methods(), latest_methods(), manage_staff(), candidate(), prepare_team(), identity(), topics() (+2 more)

### Community 62 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 63 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 64 - "Как создать и подключить свой адаптер"
Cohesion: 0.15
Nodes (13): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+5 more)

### Community 65 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 66 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 67 - "Управление проектом"
Cohesion: 0.20
Nodes (10): Выбор подхода, Исполнение, Как добавить методологию, Проверка улучшений, Сборка, Согласование, Управление проектом, Что спрашивать у заказчика (+2 more)

### Community 68 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 69 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 70 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 71 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 72 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 73 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 74 - "execution.py"
Cohesion: 0.24
Nodes (10): admission(), binding(), doc_task_keys(), experiment(), order(), positive(), prepare(), schedule() (+2 more)

### Community 75 - "interview.md"
Cohesion: 0.29
Nodes (4): Интервью, Источники методик JEBIGA, Кадровая служба, Управление

### Community 76 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 78 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 79 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 80 - "До переименования"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, До переименования, Журнал изменений JEBIGA

### Community 81 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 82 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 83 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 84 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 85 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 86 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 87 - "Как команда обновляет методики"
Cohesion: 0.12
Nodes (16): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить сотрудников, Что поручить в чате, platform(), receipt() (+8 more)

### Community 88 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 89 - "Методики кадровой службы"
Cohesion: 0.40
Nodes (5): Если в команде появятся люди, Какое решение нужно принять, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 90 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 92 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 93 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 94 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 95 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 96 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 97 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 98 - "management_practice"
Cohesion: 0.50
Nodes (4): leadership, management_practice, jebiga_executive_manager, jebiga_project_manager

### Community 100 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 519 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `Roster`, `jebiga.py`, `question`, `publications.py`, `governance.py`, `relative`, `run`, `workspace.py`, `text`, `monitor.py`, `connections.py`, `plan.py`, `portfolio.py`, `agent_brief`, `snapshot`, `digest`, `__init__.py`, `editions.py`, `build`, `manage_staff`, `Управление проектом`, `Как команда обновляет методики`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.06067845198279981 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `brief` to `__init__.py`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `question`, `Управление проектом`, `Как подключить свой модуль правил`, `editions.py`, `run`, `monitor.py`, `До переименования`, `context`, `Разработка JEBIGA`, `Память проекта, зависимости и сообщения`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.05892634207240949 - nodes in this community are weakly interconnected._
- **Why does `context()` connect `context` to `Как создать и подключить свой адаптер`, `__init__.py`, `digest`, `Управление проектом`, `Как подключить свой модуль правил`, `publications.py`, `governance.py`, `run`, `workspace.py`, `До переименования`, `Как команда обновляет методики`, `brief`, `Память проекта, зависимости и сообщения`, `manage_staff`, `snapshot`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._