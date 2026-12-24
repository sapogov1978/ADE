# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2131 nodes · 6133 edges · 129 communities (102 shown, 27 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 333 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- new_task
- knowledge.py
- interview.py
- question
- publications.py
- project_trial.py
- Registry
- portfolio.py
- plan.py
- __init__.py
- pathlib
- text
- re
- json
- profiles
- _api.py
- governance.py
- Effectiveness
- build_release.py
- management_methods
- EmployeeTests
- runtime.py
- workspace.py
- TestJEBIGA
- TestRuntime
- manage_staff
- digest
- Как команда обновляет методики
- ManagementTests
- TestQualification
- argparse
- TestWorkspace
- TestBudget
- proof
- teams.py
- TestSelection
- AdapterTests
- TestPublications
- interview_benchmark.py
- ProviderTests
- StaffMethods
- continuity/README.md
- ChatTests
- interface
- TestBuildRelease
- checked
- TestFigures
- TransportTests
- extensions.md
- Работа с JEBIGA
- usage.md
- decision
- method_sources.py
- JEBIGA Core 0.23.0
- team_catalog
- README.md
- Как собрать документы проекта
- method
- test_facts.py
- agent_brief
- brief
- Как работает JEBIGA
- commands
- compose.py
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- describe
- counts
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- fact_checking
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- Как подключить свой модуль правил
- JEBIGA-NNN
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- monitor.py
- ADR-0001. Независимость JEBIGA Core от состава команды
- template
- Независимый аудит проекта
- Независимая проверка расчётов
- Журнал изменений JEBIGA
- Что получилось на каждом этапе
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0026. Когда можно использовать прежние оценки
- Разработка JEBIGA
- PackageTests
- ADR-0005. Границы Core, общая память и обмен данными
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- ADR-0024. Полномочия и приёмка работ
- Учебный пример. Как сократить очередь на выставку
- Как испытать независимого аудитора
- chat-start.md
- Как получить недостающую экспертизу
- Что меняют инструкции специалиста JEBIGA
- Как проверить опыт
- grok.py
- Модуль управления
- language_prompt.py
- Team
- unavailable
- InvalidLanguageCode
- TestAuditRules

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
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как проверить результат до записи` --references--> `before_result()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/__init__.py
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
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (129 total, 27 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.06
Nodes (15): run(), TestAudit, TestComposition, page(), proposal(), seed(), TestChanges, fetch() (+7 more)

### Community 1 - "new_task"
Cohesion: 0.18
Nodes (25): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), include_extensions(), index() (+17 more)

### Community 2 - "knowledge.py"
Cohesion: 0.24
Nodes (21): append(), history(), accept(), exam(), examine(), pending(), process(), run() (+13 more)

### Community 3 - "interview.py"
Cohesion: 0.05
Nodes (75): Как подключить свою методику, Как получить инструкцию, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), active(), attachments() (+67 more)

### Community 4 - "question"
Cohesion: 0.07
Nodes (38): Как выбрать кадровую методику, guide(), sources(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат (+30 more)

### Community 5 - "publications.py"
Cohesion: 0.13
Nodes (20): amount(), display(), Ledger, quantities(), block_html(), budget_html(), cards(), cashflow_html() (+12 more)

### Community 6 - "project_trial.py"
Cohesion: 0.05
Nodes (32): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+24 more)

### Community 7 - "Registry"
Cohesion: 0.08
Nodes (13): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+5 more)

### Community 8 - "portfolio.py"
Cohesion: 0.11
Nodes (17): resolve(), alert(), assess(), deliver(), impact(), platform(), project(), qualifications() (+9 more)

### Community 9 - "plan.py"
Cohesion: 0.22
Nodes (16): assemble(), chapter(), current(), encode(), graph(), ids(), items(), outline() (+8 more)

### Community 10 - "__init__.py"
Cohesion: 0.12
Nodes (28): api(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, load(), prepare() (+20 more)

### Community 11 - "pathlib"
Cohesion: 0.10
Nodes (3): add_catalog(), build(), snapshot()

### Community 12 - "text"
Cohesion: 0.11
Nodes (35): proposal(), run(), apply(), check(), encode(), fields(), propose(), render() (+27 more)

### Community 13 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 14 - "json"
Cohesion: 0.12
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 15 - "profiles"
Cohesion: 0.06
Nodes (31): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+23 more)

### Community 16 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 17 - "governance.py"
Cohesion: 0.15
Nodes (27): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+19 more)

### Community 18 - "Effectiveness"
Cohesion: 0.21
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 19 - "build_release.py"
Cohesion: 0.15
Nodes (16): claude_entry(), install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent() (+8 more)

### Community 20 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 22 - "runtime.py"
Cohesion: 0.11
Nodes (36): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), credential_state() (+28 more)

### Community 23 - "workspace.py"
Cohesion: 0.14
Nodes (26): Выбор команды, Выполнение, Работа с задачей в чате, publish(), dependencies(), analyse(), Basis, commands() (+18 more)

### Community 25 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 26 - "manage_staff"
Cohesion: 0.11
Nodes (14): install(), Directory, check_team_methods(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff() (+6 more)

### Community 27 - "digest"
Cohesion: 0.22
Nodes (17): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+9 more)

### Community 28 - "Как команда обновляет методики"
Cohesion: 0.29
Nodes (7): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 30 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 31 - "argparse"
Cohesion: 0.18
Nodes (9): main(), packages(), render(), briefs(), digest(), main(), observe(), prompt() (+1 more)

### Community 34 - "proof"
Cohesion: 0.30
Nodes (11): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+3 more)

### Community 35 - "teams.py"
Cohesion: 0.09
Nodes (21): validate(), forecast(), profiles(), validate(), validate_team(), catalog(), bind(), levels() (+13 more)

### Community 40 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 43 - "continuity/README.md"
Cohesion: 0.22
Nodes (8): Выставка, Планетарий, Пункт выдачи, Что можно выпускать?, Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа

### Community 45 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 47 - "checked"
Cohesion: 0.18
Nodes (25): active_methods(), add_roles(), assign(), assignment_lock(), execute(), install_team(), language_tag(), legacy_context() (+17 more)

### Community 50 - "extensions.md"
Cohesion: 0.24
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 52 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 54 - "decision"
Cohesion: 0.07
Nodes (35): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 4. Передайте результаты исследования, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, Выбор подхода (+27 more)

### Community 55 - "method_sources.py"
Cohesion: 0.12
Nodes (11): handle(), Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report() (+3 more)

### Community 56 - "JEBIGA Core 0.23.0"
Cohesion: 0.10
Nodes (19): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение, JEBIGA Core 0.23.0, Выпуски ролей (+11 more)

### Community 57 - "team_catalog"
Cohesion: 0.38
Nodes (6): git(), team_catalog(), local(), read(), register(), Как пополнить каталог

### Community 58 - "README.md"
Cohesion: 0.07
Nodes (24): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите (+16 more)

### Community 59 - "Как собрать документы проекта"
Cohesion: 0.09
Nodes (14): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+6 more)

### Community 60 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 61 - "test_facts.py"
Cohesion: 0.28
Nodes (7): admit(), claim(), fact(), finding(), review(), TestFactLibrary, TestFacts

### Community 62 - "agent_brief"
Cohesion: 0.24
Nodes (20): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+12 more)

### Community 63 - "brief"
Cohesion: 0.06
Nodes (36): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность (+28 more)

### Community 64 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 65 - "commands"
Cohesion: 0.19
Nodes (13): commands(), commands(), commands(), commands(), commands(), commands(), commands(), result_options() (+5 more)

### Community 66 - "compose.py"
Cohesion: 0.26
Nodes (8): build(), assign(), include(), listing(), manifest(), run(), source(), read()

### Community 67 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 68 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 69 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 70 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 71 - "describe"
Cohesion: 0.22
Nodes (13): describe(), audit, coordination, engineering, execution, finance, marketing, methodology (+5 more)

### Community 72 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 73 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 74 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 75 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 76 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 77 - "fact_checking"
Cohesion: 0.18
Nodes (11): fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе, Поиск опровержений, Актуальность и отзыв публикации, Происхождение сведений, Дословность цитаты и контекст (+3 more)

### Community 78 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 79 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 80 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 81 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 82 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 83 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 84 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как проверить актуальность записи, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+2 more)

### Community 85 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 86 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 87 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 89 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 90 - "template"
Cohesion: 0.22
Nodes (3): catalog(), register(), template()

### Community 91 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 92 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 93 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 94 - "Что получилось на каждом этапе"
Cohesion: 0.25
Nodes (8): Время и расход токенов, Все даты, До исполнения, Если условия изменились перед исполнением, Карты зависимостей, Сколько стоила проверка вторым сеансом, Технический контроль, Что получилось на каждом этапе

### Community 95 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 96 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 97 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 98 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 99 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 100 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 101 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 102 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 103 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 105 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 106 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 107 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 108 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 109 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 110 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 111 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 112 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 113 - "ADR-0024. Полномочия и приёмка работ"
Cohesion: 0.50
Nodes (4): ADR-0024. Полномочия и приёмка работ, Последствия, Причина, Решение

### Community 114 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 115 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 118 - "Как получить недостающую экспертизу"
Cohesion: 0.33
Nodes (6): Как закрыть независимую проверку, Как получить недостающую экспертизу, Как поступить по результатам подбора, Как указать область поиска, От задания к составу, Подбор нескольких сотрудников

### Community 119 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.33
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 120 - "Как проверить опыт"
Cohesion: 0.33
Nodes (6): Как проверить опыт, Как провести новый опыт с Codex, Как устроены задания, Откуда берётся правильный ответ, Повторный расчёт без обращения к модели, Почему проверяем ещё раз

### Community 122 - "Модуль управления"
Cohesion: 0.40
Nodes (5): Как вести задачу, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 125 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 623 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `brief` to `knowledge.py`, `Разработка JEBIGA`, `portfolio.py`, `__init__.py`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `text`, `workspace.py`, `decision`, `Что меняют инструкции специалиста JEBIGA`, `JEBIGA Core 0.23.0`, `monitor.py`, `Как проверить опыт`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.05524752475247525 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `new_task`, `knowledge.py`, `question`, `publications.py`, `portfolio.py`, `plan.py`, `__init__.py`, `text`, `re`, `governance.py`, `runtime.py`, `workspace.py`, `manage_staff`, `digest`, `proof`, `teams.py`, `decision`, `team_catalog`, `agent_brief`, `compose.py`, `monitor.py`, `template`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05346164127238706 - nodes in this community are weakly interconnected._
- **Why does `context()` connect `__init__.py` to `proof`, `JEBIGA Core 0.23.0`, `manage_staff`, `publications.py`, `project_trial.py`, `knowledge.py`, `governance.py`, `decision`, `workspace.py`, `Как получить недостающую экспертизу`, `Модуль управления`, `Как команда обновляет методики`, `brief`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._