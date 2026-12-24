# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1995 nodes · 5867 edges · 110 communities (89 shown, 21 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 316 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- interview.py
- TestReleases
- checked
- publications.py
- Registry
- question
- qualification.py
- knowledge.py
- __init__.py
- pathlib
- decision
- _api.py
- text
- workspace.py
- re
- Roster
- runtime.py
- json
- EmployeeTests
- governance.py
- TestJEBIGA
- TestRuntime
- Effectiveness
- ManagementTests
- TestQualification
- Как собрать документы проекта
- TestWorkspace
- commands
- Как команда обновляет методики
- practice.py
- TestBudget
- tomllib
- context
- effectiveness.py
- portfolio.py
- TestSelection
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- StaffMethods
- monitor.py
- interface
- TestBuildRelease
- teams.py
- TransportTests
- extensions.md
- TestFigures
- method
- profiles
- README.md
- new_task
- Работа с JEBIGA
- ADR-0026. Когда можно использовать прежние оценки
- revision
- Как подключить свой модуль правил
- agent_brief
- digest
- Кадровая служба команды
- audit.py
- Как работает JEBIGA
- compose.py
- Независимый аудит проекта
- adapter_catalog.py
- Методологии
- language_prompt.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Team
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Журнал изменений JEBIGA
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- ADR-0019. Обновление методик и повторная проверка сотрудников
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- Как JEBIGA проверяет факты
- Источники методик JEBIGA
- ADR-0023. Оценка решений кадровой службы
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0021. Подбор сотрудников для связанных работ
- ADR-0024. Полномочия и приёмка работ
- InvalidLanguageCode
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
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
- `Как проверить актуальность записи` --references--> `memory()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/selection.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (110 total, 21 thin omitted)

### Community 0 - "interview.py"
Cohesion: 0.05
Nodes (76): Как проверить сотрудников, Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, required(), active(), attachments() (+68 more)

### Community 1 - "TestReleases"
Cohesion: 0.06
Nodes (17): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+9 more)

### Community 2 - "checked"
Cohesion: 0.18
Nodes (25): active_methods(), add_roles(), assign(), assignment_lock(), execute(), extend_task(), language_tag(), legacy_context() (+17 more)

### Community 3 - "publications.py"
Cohesion: 0.12
Nodes (22): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+14 more)

### Community 4 - "Registry"
Cohesion: 0.09
Nodes (13): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+5 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (39): Как задать главы, Как выбрать кадровую методику, sources(), 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям (+31 more)

### Community 6 - "qualification.py"
Cohesion: 0.11
Nodes (19): validate(), build(), assign(), include(), source(), read(), commands(), validate() (+11 more)

### Community 7 - "knowledge.py"
Cohesion: 0.20
Nodes (25): Как проверить изменение вручную, Заявка и решение, append(), history(), accept(), brief(), exam(), examine() (+17 more)

### Community 8 - "__init__.py"
Cohesion: 0.12
Nodes (29): api(), load(), prepare(), before_brief(), before_result(), check_team_methods(), dispatch(), latest_methods() (+21 more)

### Community 9 - "pathlib"
Cohesion: 0.12
Nodes (3): add_catalog(), build(), snapshot()

### Community 10 - "decision"
Cohesion: 0.08
Nodes (27): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 4. Передайте результаты исследования, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 1. Опишите задание (+19 more)

### Community 11 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 12 - "text"
Cohesion: 0.13
Nodes (34): experiment(), check_conditions(), current_files(), day(), gate(), guard(), open_claim(), participant() (+26 more)

### Community 13 - "workspace.py"
Cohesion: 0.09
Nodes (31): require_refs(), Basis, commands(), entry(), graph(), identifier(), latest(), latest_notice() (+23 more)

### Community 14 - "re"
Cohesion: 0.12
Nodes (19): Directory, preview(), review_result(), calculation(), number(), calculations(), confirm(), directive() (+11 more)

### Community 15 - "Roster"
Cohesion: 0.17
Nodes (5): match(), now(), permission(), Roster, same_method()

### Community 16 - "runtime.py"
Cohesion: 0.10
Nodes (36): Как добавить методологию, Как получить инструкцию, Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA (+28 more)

### Community 17 - "json"
Cohesion: 0.12
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 19 - "governance.py"
Cohesion: 0.15
Nodes (28): gate(), admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive() (+20 more)

### Community 21 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 24 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 25 - "Как собрать документы проекта"
Cohesion: 0.12
Nodes (11): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор, Document (+3 more)

### Community 27 - "commands"
Cohesion: 0.21
Nodes (13): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+5 more)

### Community 28 - "Как команда обновляет методики"
Cohesion: 0.29
Nodes (6): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить несколько проектов, Что поручить в чате, platform()

### Community 29 - "practice.py"
Cohesion: 0.31
Nodes (10): catalog(), check(), exact(), grant(), link(), run(), summary(), template() (+2 more)

### Community 32 - "tomllib"
Cohesion: 0.22
Nodes (3): main(), packages(), render()

### Community 33 - "context"
Cohesion: 0.07
Nodes (32): Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как разобрать карточку из системы управления проектами, Как собрать команду (+24 more)

### Community 34 - "effectiveness.py"
Cohesion: 0.16
Nodes (20): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Как сопоставить испытание с приёмкой, check_plan(), collect(), criteria(), evidence() (+12 more)

### Community 35 - "portfolio.py"
Cohesion: 0.08
Nodes (23): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Расчёты и поручения, Сборка, Согласование, Управление проектом (+15 more)

### Community 39 - "Разработка JEBIGA"
Cohesion: 0.10
Nodes (13): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик, Проверка универсальности (+5 more)

### Community 40 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 43 - "monitor.py"
Cohesion: 0.08
Nodes (13): handle(), Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report() (+5 more)

### Community 44 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 46 - "teams.py"
Cohesion: 0.14
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 48 - "extensions.md"
Cohesion: 0.17
Nodes (9): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+1 more)

### Community 51 - "method"
Cohesion: 0.05
Nodes (69): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+61 more)

### Community 52 - "profiles"
Cohesion: 0.06
Nodes (31): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+23 more)

### Community 53 - "README.md"
Cohesion: 0.12
Nodes (14): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего, Как запустить, Как работает платформа (+6 more)

### Community 54 - "new_task"
Cohesion: 0.18
Nodes (22): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), install_pack(), installed_entries() (+14 more)

### Community 55 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 57 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 58 - "revision"
Cohesion: 0.13
Nodes (20): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, git(), index(), install_team() (+12 more)

### Community 59 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как проверить актуальность записи, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+2 more)

### Community 60 - "agent_brief"
Cohesion: 0.24
Nodes (20): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+12 more)

### Community 61 - "digest"
Cohesion: 0.18
Nodes (14): install(), proposal(), run(), apply(), check(), encode(), fields(), guide() (+6 more)

### Community 62 - "Кадровая служба команды"
Cohesion: 0.14
Nodes (14): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды, Как закрыть независимую проверку, Как получить недостающую экспертизу, Как поступить по результатам подбора (+6 more)

### Community 63 - "audit.py"
Cohesion: 0.28
Nodes (9): check_report(), current(), decide(), finish(), materials(), prepare(), reviews(), run() (+1 more)

### Community 64 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 65 - "compose.py"
Cohesion: 0.40
Nodes (3): listing(), manifest(), run()

### Community 66 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 67 - "adapter_catalog.py"
Cohesion: 0.33
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 68 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 70 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 71 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 72 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 73 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 74 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 76 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 77 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 78 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 79 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 80 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 81 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 82 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 83 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 84 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 85 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 86 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 87 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 88 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 89 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 90 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 91 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 92 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 93 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 94 - "Источники методик JEBIGA"
Cohesion: 0.40
Nodes (5): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление

### Community 95 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 96 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 97 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 98 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 99 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 100 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 101 - "ADR-0024. Полномочия и приёмка работ"
Cohesion: 0.50
Nodes (4): ADR-0024. Полномочия и приёмка работ, Последствия, Причина, Решение

### Community 103 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 104 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 105 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 106 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 107 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 108 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 569 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `context`, `portfolio.py`, `question`, `Разработка JEBIGA`, `decision`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `extensions.md`, `Работа с JEBIGA`, `digest`, `Кадровая служба команды`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `interview.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05118601747815231 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `publications.py`, `question`, `qualification.py`, `knowledge.py`, `__init__.py`, `text`, `workspace.py`, `re`, `Roster`, `runtime.py`, `governance.py`, `context`, `effectiveness.py`, `portfolio.py`, `monitor.py`, `teams.py`, `new_task`, `revision`, `agent_brief`, `digest`, `compose.py`, `adapter_catalog.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.06192259675405743 - nodes in this community are weakly interconnected._
- **Why does `Как проверить квалификацию исполнителя` connect `decision` to `qualification.md`, `knowledge.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._