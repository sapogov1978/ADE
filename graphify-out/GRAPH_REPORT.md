# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1704 nodes · 5010 edges · 103 communities (87 shown, 16 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 285 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- method_sources.py
- jebiga.py
- Roster
- TestReleases
- question
- compose.py
- publications.py
- text
- _api.py
- workspace.py
- Registry
- method
- knowledge.py
- connections.py
- qualification.py
- plan.py
- json
- TestJEBIGA
- TestRuntime
- __init__.py
- digest
- monitor.py
- EmployeeTests
- ManagementTests
- governance.py
- TestWorkspace
- TestBudget
- TestQualification
- proof
- AdapterTests
- TestPublications
- editions.py
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- README.md
- interface
- TestBuildRelease
- build_release.py
- TransportTests
- profiles
- interview.py
- Работа с JEBIGA
- CONCEPT.md
- fact_checks.py
- Как работает JEBIGA
- extensions.md
- checked
- agent_brief
- read_profile
- revision
- context
- Управление проектом
- commands
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0017. Актуальность решений и границы вопросов заказчику
- subprocess
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как подключить свой модуль правил
- Как создать и подключить свой адаптер
- history
- brief
- platform
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- execution.py
- Методики интервью и проверка работы аналитика
- JEBIGA-NNN
- Как подключить модель сотруднику
- tomllib
- До переименования
- ADR-0001. Независимость JEBIGA Core от состава команды
- Как команда управляет проектом
- runtime.py
- teams.py
- Независимая проверка расчётов
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- 0015-continuous-improvement.md
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0018. Пакеты методик и проверка результатов
- new_task
- hashlib
- manage_staff
- adapter_catalog.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0014. Управление исполнением и отклонениями
- Учебный пример. Как сократить очередь на выставку
- Как проходит интервью
- Источники методик JEBIGA
- plan/observations.md
- Справочник подключений JEBIGA
- Document
- install.py

## God Nodes (most connected - your core abstractions)
1. `checked()` - 96 edges
2. `text()` - 60 edges
3. `TestReleases` - 52 edges
4. `digest()` - 49 edges
5. `profiles()` - 41 edges
6. `check_path()` - 37 edges
7. `agent_brief()` - 36 edges
8. `main()` - 36 edges
9. `run()` - 33 edges
10. `proof()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Два способа выдачи` --references--> `brief()`  [INFERRED]
  docs/adr/0006-runtime-adapters.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Среды исполнения` --references--> `brief()`  [INFERRED]
  docs/core.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Как добавить экспертизу` --references--> `brief()`  [INFERRED]
  docs/development.md → .agents/skills/jebiga/scripts/policy/knowledge.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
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

## Communities (103 total, 16 thin omitted)

### Community 0 - "method_sources.py"
Cohesion: 0.13
Nodes (19): main(), fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+11 more)

### Community 1 - "jebiga.py"
Cohesion: 0.14
Nodes (14): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), legacy_context(), main(), method_for(), open_task() (+6 more)

### Community 2 - "Roster"
Cohesion: 0.15
Nodes (5): commands(), now(), permission(), Roster, same_method()

### Community 3 - "TestReleases"
Cohesion: 0.06
Nodes (13): run(), TestAudit, TestComposition, page(), proposal(), seed(), TestChanges, fetch() (+5 more)

### Community 4 - "question"
Cohesion: 0.06
Nodes (44): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, 1. Определите, что проверить, 2. Запросите подбор (+36 more)

### Community 5 - "compose.py"
Cohesion: 0.12
Nodes (12): build(), assign(), include(), commands(), listing(), manifest(), run(), source() (+4 more)

### Community 6 - "publications.py"
Cohesion: 0.12
Nodes (20): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+12 more)

### Community 7 - "text"
Cohesion: 0.16
Nodes (18): review_result(), project(), publish(), text(), calculation(), calculations(), confirm(), directive() (+10 more)

### Community 9 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 10 - "workspace.py"
Cohesion: 0.08
Nodes (42): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+34 more)

### Community 11 - "Registry"
Cohesion: 0.14
Nodes (7): Как проверить сотрудников, Registry, failures(), Requirements, receipt(), receipt_path(), affected()

### Community 12 - "method"
Cohesion: 0.10
Nodes (35): describe(), method(), audit, coordination, engineering, execution, leadership, management_methods (+27 more)

### Community 13 - "knowledge.py"
Cohesion: 0.23
Nodes (19): append(), accept(), catalog(), exam(), examine(), process(), run(), run_trial() (+11 more)

### Community 14 - "connections.py"
Cohesion: 0.29
Nodes (12): credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers(), require_key() (+4 more)

### Community 15 - "qualification.py"
Cohesion: 0.16
Nodes (16): commands(), bind(), catalog(), check(), exact(), get(), grant(), link() (+8 more)

### Community 16 - "plan.py"
Cohesion: 0.23
Nodes (18): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+10 more)

### Community 17 - "json"
Cohesion: 0.15
Nodes (3): method_report(), reviewed(), TestAuditRules

### Community 19 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 20 - "__init__.py"
Cohesion: 0.16
Nodes (19): load(), before_brief(), before_result(), check_team_methods(), dispatch(), prepare_run(), prepare_team(), qualify() (+11 more)

### Community 21 - "digest"
Cohesion: 0.18
Nodes (11): assess(), assignments(), deliver(), dependencies(), impact(), project(), qualifications(), received() (+3 more)

### Community 22 - "monitor.py"
Cohesion: 0.09
Nodes (14): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+6 more)

### Community 25 - "governance.py"
Cohesion: 0.24
Nodes (19): portfolio(), positions(), active(), assess(), catalog(), check_basis(), current(), gate() (+11 more)

### Community 29 - "proof"
Cohesion: 0.21
Nodes (15): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+7 more)

### Community 33 - "editions.py"
Cohesion: 0.16
Nodes (14): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, apply(), check(), encode() (+6 more)

### Community 34 - "Разработка JEBIGA"
Cohesion: 0.12
Nodes (17): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Что поручить в чате, Как выбрать методику, Испытания аналитика (+9 more)

### Community 35 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 37 - "README.md"
Cohesion: 0.26
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 38 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 40 - "build_release.py"
Cohesion: 0.26
Nodes (11): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_components(), build_core(), build_module() (+3 more)

### Community 42 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 44 - "interview.py"
Cohesion: 0.24
Nodes (19): required(), field(), add_areas(), amend(), apply(), assess(), assess_domain(), document_matches() (+11 more)

### Community 45 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 46 - "CONCEPT.md"
Cohesion: 0.19
Nodes (7): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение, Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 47 - "fact_checks.py"
Cohesion: 0.16
Nodes (14): attachments(), changed_files(), citation(), classify(), evidence(), inline(), replace(), local_digest() (+6 more)

### Community 48 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 49 - "extensions.md"
Cohesion: 0.26
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 50 - "checked"
Cohesion: 0.24
Nodes (22): active_methods(), add_roles(), assign(), current_catalog(), extend_task(), install_pack(), installed_entries(), latest_version() (+14 more)

### Community 51 - "agent_brief"
Cohesion: 0.24
Nodes (20): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+12 more)

### Community 52 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 53 - "revision"
Cohesion: 0.16
Nodes (15): Протокол адаптера, git(), index(), install_team(), read_profile(), register_team(), revision(), team_catalog() (+7 more)

### Community 54 - "context"
Cohesion: 0.11
Nodes (23): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления (+15 more)

### Community 55 - "Управление проектом"
Cohesion: 0.09
Nodes (14): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка улучшений, Расчёты и поручения, Сборка, Согласование (+6 more)

### Community 56 - "commands"
Cohesion: 0.27
Nodes (10): commands(), commands(), commands(), commands(), result_options(), commands(), commands(), commands() (+2 more)

### Community 57 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 58 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 59 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.18
Nodes (10): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение, ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия (+2 more)

### Community 60 - "subprocess"
Cohesion: 0.17
Nodes (7): handle(), invoke(), handle(), settings(), add_catalog(), build(), snapshot()

### Community 61 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 62 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 63 - "Как подключить свой модуль правил"
Cohesion: 0.14
Nodes (12): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи (+4 more)

### Community 64 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 65 - "history"
Cohesion: 0.13
Nodes (18): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду (+10 more)

### Community 66 - "brief"
Cohesion: 0.11
Nodes (20): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение (+12 more)

### Community 67 - "platform"
Cohesion: 0.25
Nodes (7): platform(), ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 68 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 69 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 70 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 71 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 72 - "execution.py"
Cohesion: 0.22
Nodes (10): admission(), binding(), doc_task_keys(), experiment(), order(), positive(), prepare(), schedule() (+2 more)

### Community 73 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 74 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 75 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 76 - "tomllib"
Cohesion: 0.31
Nodes (3): main(), packages(), render()

### Community 77 - "До переименования"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, До переименования, Журнал изменений JEBIGA

### Community 78 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 79 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 80 - "runtime.py"
Cohesion: 0.33
Nodes (11): blocked(), describe(), discover(), manage(), path_for(), profile(), profiles(), read_profile() (+3 more)

### Community 81 - "teams.py"
Cohesion: 0.24
Nodes (6): field(), from_archive(), read(), load(), manifest(), Team

### Community 82 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 83 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 84 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 85 - "0015-continuous-improvement.md"
Cohesion: 0.40
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 86 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 87 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 88 - "new_task"
Cohesion: 0.24
Nodes (11): catalog(), check_conflicts(), describe(), extension_catalog(), include_extensions(), local_profiles(), new_task(), parse_expertise() (+3 more)

### Community 89 - "hashlib"
Cohesion: 0.24
Nodes (11): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), method(), method_context(), method_file() (+3 more)

### Community 90 - "manage_staff"
Cohesion: 0.30
Nodes (7): Directory, latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), alert()

### Community 91 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 92 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 93 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 94 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 95 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 96 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 97 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 98 - "Источники методик JEBIGA"
Cohesion: 0.67
Nodes (3): Интервью, Источники методик JEBIGA, Управление

### Community 100 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 102 - "install.py"
Cohesion: 0.47
Nodes (3): install(), module_payload(), payload()

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 487 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `jebiga.py`, `Roster`, `question`, `compose.py`, `publications.py`, `text`, `workspace.py`, `Registry`, `knowledge.py`, `connections.py`, `qualification.py`, `plan.py`, `__init__.py`, `digest`, `monitor.py`, `governance.py`, `proof`, `editions.py`, `agent_brief`, `revision`, `Управление проектом`, `runtime.py`, `teams.py`, `new_task`, `manage_staff`, `adapter_catalog.py`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `method_sources.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13105413105413105 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `brief` to `history`, `editions.py`, `Разработка JEBIGA`, `question`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `knowledge.py`, `До переименования`, `context`, `Управление проектом`, `monitor.py`, `Как подключить свой модуль правил`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Should `jebiga.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14461538461538462 - nodes in this community are weakly interconnected._
- **Why does `context()` connect `context` to `Как создать и подключить свой адаптер`, `history`, `Разработка JEBIGA`, `brief`, `publications.py`, `workspace.py`, `knowledge.py`, `До переименования`, `__init__.py`, `revision`, `Управление проектом`, `governance.py`, `manage_staff`, `proof`, `Как подключить свой модуль правил`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._