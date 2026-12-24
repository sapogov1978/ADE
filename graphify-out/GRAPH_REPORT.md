# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2128 nodes · 6128 edges · 128 communities (103 shown, 25 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 332 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- knowledge.py
- method_sources.py
- jebiga.py
- teams.py
- question
- publications.py
- project_trial.py
- snapshot
- pathlib
- Registry
- text
- re
- governance.py
- TestWorkspace
- _api.py
- json
- Effectiveness
- build_release.py
- EmployeeTests
- connections.py
- digest
- TestJEBIGA
- TestRuntime
- Roster
- runtime.py
- ManagementTests
- TestQualification
- Как проверить квалификацию исполнителя
- audit.py
- method
- TestSelection
- argparse
- AdapterTests
- TestPublications
- profiles
- interview_benchmark.py
- ProviderTests
- StaffMethods
- ChatTests
- interface
- TestBuildRelease
- Team
- TransportTests
- TestFigures
- usage.md
- README.md
- Работа с JEBIGA
- hashlib
- Как собрать документы проекта
- fact_checks.py
- context
- __init__.py
- continuity/README.md
- TestBudget
- revision
- Как подключить свой модуль правил
- workspace.py
- interview.py
- Кадровая служба команды
- Как работает JEBIGA
- qualification.py
- agent_brief
- portfolio.py
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Разработка JEBIGA
- techniques.py
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- Управление проектом
- checked
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- read_profile
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- Как проверить опыт
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0005. Границы Core, общая память и обмен данными
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Что получилось на каждом этапе
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- JEBIGA-NNN
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- Память проекта, зависимости и сообщения
- practice.py
- ADR-0001. Независимость JEBIGA Core от состава команды
- test_facts.py
- Что меняют инструкции специалиста JEBIGA
- adapter_catalog.py
- До переименования
- Project
- extensions.md
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- Как запустить JEBIGA в своём чате
- Как создать и подключить свой адаптер
- Свои агенты и компетенции
- language_prompt.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- markdown
- Учебный пример. Как сократить очередь на выставку
- Когда подключать модель к JEBIGA
- Как испытать независимого аудитора
- chat-start.md
- Протокол сравнения на проектах с изменениями
- InvalidLanguageCode

## God Nodes (most connected - your core abstractions)
1. `checked()` - 102 edges
2. `text()` - 76 edges
3. `digest()` - 65 edges
4. `TestReleases` - 58 edges
5. `method()` - 57 edges
6. `profiles()` - 44 edges
7. `proof()` - 42 edges
8. `check_path()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Интервью прежних версий` --references--> `history()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/policy/editions.py
- `Два способа выдачи` --references--> `brief()`  [INFERRED]
  docs/adr/0006-runtime-adapters.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Если чат принимает только текст` --references--> `brief()`  [INFERRED]
  docs/chats.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Условия и ограничения` --references--> `brief()`  [INFERRED]
  docs/comparison/README.md → .agents/skills/jebiga/scripts/policy/knowledge.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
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

## Communities (128 total, 25 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.05
Nodes (16): run(), TestAudit, TestComposition, decision(), page(), proposal(), seed(), TestChanges (+8 more)

### Community 1 - "knowledge.py"
Cohesion: 0.15
Nodes (27): Заявка и решение, append(), history(), accept(), alert(), brief(), exam(), examine() (+19 more)

### Community 2 - "method_sources.py"
Cohesion: 0.12
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 3 - "jebiga.py"
Cohesion: 0.19
Nodes (27): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), include_extensions(), index() (+19 more)

### Community 4 - "teams.py"
Cohesion: 0.10
Nodes (25): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+17 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (38): Как выбрать кадровую методику, guide(), sources(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат (+30 more)

### Community 6 - "publications.py"
Cohesion: 0.12
Nodes (22): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+14 more)

### Community 7 - "project_trial.py"
Cohesion: 0.10
Nodes (21): Подключение модели, aggregate(), changes(), demo(), demo_table(), diff(), evaluate(), expected() (+13 more)

### Community 8 - "snapshot"
Cohesion: 0.22
Nodes (16): load(), prepare(), require_refs(), before_brief(), before_result(), prepare_run(), qualify(), registry() (+8 more)

### Community 9 - "pathlib"
Cohesion: 0.10
Nodes (4): invoke(), reviewed(), build(), snapshot()

### Community 10 - "Registry"
Cohesion: 0.06
Nodes (23): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+15 more)

### Community 11 - "text"
Cohesion: 0.12
Nodes (41): current(), decide(), gate(), experiment(), order(), positive(), prepare(), schedule() (+33 more)

### Community 12 - "re"
Cohesion: 0.19
Nodes (17): Расчёты и поручения, preview(), review_result(), calculation(), number(), calculations(), directive(), document() (+9 more)

### Community 13 - "governance.py"
Cohesion: 0.25
Nodes (19): portfolio(), positions(), active(), assess(), check_basis(), current(), descriptions(), gate() (+11 more)

### Community 15 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 16 - "json"
Cohesion: 0.09
Nodes (6): handle(), handle(), settings(), method_report(), TestAuditRules, add_catalog()

### Community 17 - "Effectiveness"
Cohesion: 0.22
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 18 - "build_release.py"
Cohesion: 0.16
Nodes (16): claude_entry(), install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent() (+8 more)

### Community 20 - "connections.py"
Cohesion: 0.27
Nodes (13): entry(), credential_state(), discover(), environment(), get_key(), local_models(), matches(), providers() (+5 more)

### Community 21 - "digest"
Cohesion: 0.22
Nodes (17): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+9 more)

### Community 23 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 24 - "Roster"
Cohesion: 0.19
Nodes (3): now(), permission(), Roster

### Community 25 - "runtime.py"
Cohesion: 0.33
Nodes (11): blocked(), describe(), discover(), manage(), path_for(), profile(), profiles(), read_profile() (+3 more)

### Community 27 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 28 - "Как проверить квалификацию исполнителя"
Cohesion: 0.22
Nodes (9): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+1 more)

### Community 29 - "audit.py"
Cohesion: 0.31
Nodes (7): check_report(), finish(), materials(), prepare(), reviews(), run(), start()

### Community 30 - "method"
Cohesion: 0.05
Nodes (69): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+61 more)

### Community 32 - "argparse"
Cohesion: 0.18
Nodes (9): main(), packages(), render(), briefs(), digest(), main(), observe(), prompt() (+1 more)

### Community 35 - "profiles"
Cohesion: 0.06
Nodes (31): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+23 more)

### Community 36 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 40 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 48 - "README.md"
Cohesion: 0.08
Nodes (24): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите (+16 more)

### Community 49 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 50 - "hashlib"
Cohesion: 0.24
Nodes (11): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), method(), method_context(), method_file() (+3 more)

### Community 51 - "Как собрать документы проекта"
Cohesion: 0.11
Nodes (12): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+4 more)

### Community 52 - "fact_checks.py"
Cohesion: 0.17
Nodes (15): active(), attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest() (+7 more)

### Community 53 - "context"
Cohesion: 0.09
Nodes (27): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом (+19 more)

### Community 54 - "__init__.py"
Cohesion: 0.07
Nodes (25): commands(), commands(), commands(), Directory, commands(), commands(), check_team_methods(), commands() (+17 more)

### Community 55 - "continuity/README.md"
Cohesion: 0.22
Nodes (8): Выставка, Планетарий, Пункт выдачи, Что можно выпускать?, Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа

### Community 57 - "revision"
Cohesion: 0.08
Nodes (27): Протокол адаптера, Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, 1. Соберите команду, 2. Зарегистрируйте утверждение (+19 more)

### Community 58 - "Как подключить свой модуль правил"
Cohesion: 0.13
Nodes (13): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить актуальность записи (+5 more)

### Community 59 - "workspace.py"
Cohesion: 0.16
Nodes (23): Выбор команды, Выполнение, Работа с задачей в чате, publish(), dependencies(), analyse(), Basis, commands() (+15 more)

### Community 60 - "interview.py"
Cohesion: 0.23
Nodes (20): required(), classify(), field(), add_areas(), amend(), apply(), assess(), assess_domain() (+12 more)

### Community 61 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 62 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 63 - "qualification.py"
Cohesion: 0.12
Nodes (10): admission(), binding(), doc_task_keys(), bind(), read_definition(), read_log(), alternative(), combinations() (+2 more)

### Community 64 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 65 - "portfolio.py"
Cohesion: 0.11
Nodes (15): Что спрашивать у заказчика, resolve(), assignments(), deliver(), impact(), platform(), project(), received() (+7 more)

### Community 66 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 67 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 68 - "Разработка JEBIGA"
Cohesion: 0.07
Nodes (21): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, Как выбрать методику (+13 more)

### Community 69 - "techniques.py"
Cohesion: 0.29
Nodes (9): main(), catalog(), check(), focus_keys(), known(), read(), recommend(), text() (+1 more)

### Community 70 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 71 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 72 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 73 - "Управление проектом"
Cohesion: 0.20
Nodes (10): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка улучшений, Сборка, Согласование, Управление проектом (+2 more)

### Community 74 - "checked"
Cohesion: 0.17
Nodes (24): active_methods(), add_roles(), assign(), assignment_lock(), execute(), language_tag(), legacy_context(), load_policy() (+16 more)

### Community 75 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 76 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 77 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 78 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 79 - "Как проверить опыт"
Cohesion: 0.33
Nodes (6): Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз

### Community 80 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 81 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 82 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 83 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 84 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 85 - "Что получилось на каждом этапе"
Cohesion: 0.29
Nodes (7): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Что получилось на каждом этапе

### Community 86 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 87 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 88 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 89 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 90 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 91 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 92 - "practice.py"
Cohesion: 0.12
Nodes (21): install(), proposal(), run(), apply(), check(), encode(), fields(), propose() (+13 more)

### Community 93 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 94 - "test_facts.py"
Cohesion: 0.28
Nodes (7): admit(), claim(), fact(), finding(), review(), TestFactLibrary, TestFacts

### Community 95 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 96 - "adapter_catalog.py"
Cohesion: 0.33
Nodes (7): commands(), discover(), load(), manage(), metadata(), path_for(), commands()

### Community 97 - "До переименования"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, До переименования, Журнал изменений JEBIGA

### Community 99 - "extensions.md"
Cohesion: 0.24
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 100 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 101 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 102 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 103 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 104 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 105 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 106 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 107 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 108 - "Как запустить JEBIGA в своём чате"
Cohesion: 0.40
Nodes (5): Если чат открывает локальный проект, Если чат принимает ZIP и выполняет Python, Если чат принимает только текст, Как запустить JEBIGA в своём чате, Когда нужен отдельный ключ

### Community 109 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение своего API, Пробное задание, Создание, Установка

### Community 110 - "Свои агенты и компетенции"
Cohesion: 0.33
Nodes (6): Где искать готовые решения, Как добавить методику, Как назначить экспертизу, Как определить и проверить компетенцию, Как создать агента, Свои агенты и компетенции

### Community 112 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 113 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 114 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 115 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 116 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 117 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 118 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.21
Nodes (8): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение, ADR-0024. Полномочия и приёмка работ, Последствия, Причина, Решение

### Community 120 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 121 - "Когда подключать модель к JEBIGA"
Cohesion: 0.50
Nodes (4): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA

### Community 123 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 126 - "Протокол сравнения на проектах с изменениями"
Cohesion: 0.50
Nodes (4): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 621 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `portfolio.py`, `До переименования`, `Разработка JEBIGA`, `Как подключить свой модуль правил`, `Управление проектом`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Как запустить JEBIGA в своём чате`, `Свои агенты и компетенции`, `practice.py`, `Как проверить опыт`, `context`, `Когда подключать модель к JEBIGA`, `Протокол сравнения на проектах с изменениями`, `Память проекта, зависимости и сообщения`, `Как проверить квалификацию исполнителя`, `Кадровая служба команды`, `Что меняют инструкции специалиста JEBIGA`, `revision`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.05494078819646671 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `knowledge.py`, `jebiga.py`, `teams.py`, `question`, `publications.py`, `snapshot`, `Registry`, `text`, `re`, `governance.py`, `connections.py`, `digest`, `Roster`, `runtime.py`, `__init__.py`, `revision`, `workspace.py`, `qualification.py`, `agent_brief`, `portfolio.py`, `Управление проектом`, `practice.py`, `adapter_catalog.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Should `method_sources.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11594202898550725 - nodes in this community are weakly interconnected._
- **Why does `method()` connect `method` to `teams.py`, `text`, `governance.py`, `digest`, `practice.py`, `qualification.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._