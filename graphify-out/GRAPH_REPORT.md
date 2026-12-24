# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2117 nodes · 6109 edges · 124 communities (103 shown, 21 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 331 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- pathlib
- checked
- manage_staff
- method_sources.py
- question
- publications.py
- Registry
- project_trial.py
- connections.py
- json
- teams.py
- governance.py
- test_knowledge.py
- digest
- _api.py
- method
- workspace.py
- __init__.py
- knowledge.py
- re
- Effectiveness
- build_release.py
- EmployeeTests
- TestJEBIGA
- TestRuntime
- text
- ManagementTests
- TestQualification
- monitor.py
- TestWorkspace
- qualification.py
- TestBudget
- proof
- TestSelection
- argparse
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- StaffMethods
- profiles
- interface
- TestBuildRelease
- extensions.md
- TransportTests
- agent_brief
- TestFigures
- Работа с JEBIGA
- context
- effectiveness.py
- ADR-0021. Подбор сотрудников для связанных работ
- Что получилось на каждом этапе
- runtime.py
- Как JEBIGA проверяет факты
- README.md
- Кадровая служба команды
- Как работает JEBIGA
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- revision
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- fact_checks.py
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- interview.py
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- Что меняют инструкции специалиста JEBIGA
- Журнал изменений JEBIGA
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- read_profile
- Как подключить свой модуль правил
- amend
- main
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Как испытать независимого аудитора
- chat-start.md
- counts
- team_catalog
- Как команда обновляет методики
- selection.py
- techniques.py
- Бюджет проекта
- message
- PackageTests
- ADR-0005. Границы Core, общая память и обмен данными
- Память проекта, зависимости и сообщения
- grok.py
- Модуль управления
- Как принять результат
- language_prompt.py
- unavailable
- ADR-0026. Когда можно использовать прежние оценки
- Источники методик JEBIGA
- ADR-0023. Оценка решений кадровой службы
- ADR-0024. Полномочия и приёмка работ
- Выполнение
- JEBIGA
- Как проходит интервью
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
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `2. Зарегистрируйте утверждение` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/facts.md → tests/test_knowledge.py
- `Решение` --references--> `platform()`  [INFERRED]
  docs/adr/0020-knowledge-notifications.md → .agents/skills/jebiga/scripts/policy/portfolio.py
- `Как проверить актуальность записи` --references--> `memory()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py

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

## Communities (124 total, 21 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.05
Nodes (20): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+12 more)

### Community 1 - "pathlib"
Cohesion: 0.13
Nodes (3): add_catalog(), build(), snapshot()

### Community 2 - "checked"
Cohesion: 0.17
Nodes (35): active_methods(), add_roles(), assign(), check_conflicts(), current_catalog(), extend_task(), extension_catalog(), include_extensions() (+27 more)

### Community 3 - "manage_staff"
Cohesion: 0.12
Nodes (12): Directory, latest_methods(), manage_staff(), candidate(), method_updates(), show_staff(), alert(), match() (+4 more)

### Community 4 - "method_sources.py"
Cohesion: 0.10
Nodes (14): inspect(), main(), Document, fetch(), fingerprint(), main(), NoRedirect, refresh() (+6 more)

### Community 5 - "question"
Cohesion: 0.07
Nodes (35): 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись, Интервью JEBIGA (+27 more)

### Community 6 - "publications.py"
Cohesion: 0.12
Nodes (22): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+14 more)

### Community 7 - "Registry"
Cohesion: 0.11
Nodes (4): Registry, failures(), Requirements, basis()

### Community 8 - "project_trial.py"
Cohesion: 0.07
Nodes (20): aggregate(), changes(), diff(), evaluate(), expected(), markdown(), report(), simple() (+12 more)

### Community 9 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 10 - "json"
Cohesion: 0.10
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 11 - "teams.py"
Cohesion: 0.09
Nodes (24): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+16 more)

### Community 12 - "governance.py"
Cohesion: 0.14
Nodes (29): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+21 more)

### Community 13 - "test_knowledge.py"
Cohesion: 0.07
Nodes (29): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка улучшений, Расчёты и поручения, Сборка, Согласование (+21 more)

### Community 14 - "digest"
Cohesion: 0.13
Nodes (22): apply(), check(), encode(), fields(), propose(), render(), resolve(), revise() (+14 more)

### Community 15 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 16 - "method"
Cohesion: 0.05
Nodes (69): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+61 more)

### Community 17 - "workspace.py"
Cohesion: 0.27
Nodes (12): analyse(), Basis, commands(), entry(), graph(), latest(), memory(), described() (+4 more)

### Community 18 - "__init__.py"
Cohesion: 0.12
Nodes (23): load(), install(), prepare(), proposal(), run(), before_brief(), before_result(), check_team_methods() (+15 more)

### Community 19 - "knowledge.py"
Cohesion: 0.22
Nodes (22): Заявка и решение, append(), history(), accept(), brief(), exam(), examine(), pending() (+14 more)

### Community 20 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 21 - "Effectiveness"
Cohesion: 0.24
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 22 - "build_release.py"
Cohesion: 0.16
Nodes (16): claude_entry(), install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent() (+8 more)

### Community 25 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 26 - "text"
Cohesion: 0.13
Nodes (34): experiment(), check_conditions(), current_files(), day(), gate(), guard(), open_claim(), participant() (+26 more)

### Community 28 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 29 - "monitor.py"
Cohesion: 0.10
Nodes (11): Как добавить свой формат, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор, Document (+3 more)

### Community 31 - "qualification.py"
Cohesion: 0.11
Nodes (22): commands(), commands(), commands(), commands(), commands(), profiles(), commands(), result_options() (+14 more)

### Community 33 - "proof"
Cohesion: 0.21
Nodes (15): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+7 more)

### Community 35 - "argparse"
Cohesion: 0.15
Nodes (9): main(), packages(), render(), briefs(), digest(), main(), observe(), prompt() (+1 more)

### Community 38 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 39 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 42 - "profiles"
Cohesion: 0.06
Nodes (33): catalog(), describe(), profiles(), read_profile(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist (+25 more)

### Community 43 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 45 - "extensions.md"
Cohesion: 0.12
Nodes (14): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+6 more)

### Community 48 - "agent_brief"
Cohesion: 0.21
Nodes (22): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+14 more)

### Community 51 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 52 - "context"
Cohesion: 0.14
Nodes (18): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA Core 0.23.0, Выпуски ролей, Модуль управления (+10 more)

### Community 53 - "effectiveness.py"
Cohesion: 0.15
Nodes (20): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Как сопоставить испытание с приёмкой, check_plan(), collect(), criteria(), evidence() (+12 more)

### Community 54 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 55 - "Что получилось на каждом этапе"
Cohesion: 0.09
Nodes (21): Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом, Как это использовать, Помогает ли JEBIGA, когда условия проекта меняются, Что проверили, Что произошло после ответа (+13 more)

### Community 56 - "runtime.py"
Cohesion: 0.19
Nodes (19): commands(), blocked(), commands(), describe(), discover(), dispatch(), invoke(), manage() (+11 more)

### Community 57 - "Как JEBIGA проверяет факты"
Cohesion: 0.40
Nodes (5): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите

### Community 58 - "README.md"
Cohesion: 0.19
Nodes (10): Как запустить, Как работает платформа, Как скачать, Лицензия, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции (+2 more)

### Community 59 - "Кадровая служба команды"
Cohesion: 0.10
Nodes (19): Как задать главы, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды, Как выбрать кадровую методику, Как закрыть независимую проверку (+11 more)

### Community 60 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 61 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 62 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 63 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.07
Nodes (25): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания, ADR-0002. Управление составом команды и жизненным циклом компетенций (+17 more)

### Community 64 - "revision"
Cohesion: 0.10
Nodes (21): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски (+13 more)

### Community 65 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 66 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 67 - "fact_checks.py"
Cohesion: 0.18
Nodes (14): active(), attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest() (+6 more)

### Community 68 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 69 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 70 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 71 - "interview.py"
Cohesion: 0.22
Nodes (15): assess(), document_matches(), encode(), expert_admission(), method(), method_context(), method_file(), profile_catalog() (+7 more)

### Community 72 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 73 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 74 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 75 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 76 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 77 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 78 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 79 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 80 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 81 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 82 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.08
Nodes (21): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение, ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина (+13 more)

### Community 83 - "Что меняют инструкции специалиста JEBIGA"
Cohesion: 0.29
Nodes (6): Где ответы разошлись, Как проверить результаты, Как считали токены и время, Сравнение по функциям, Условия и ограничения, Что меняют инструкции специалиста JEBIGA

### Community 84 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 85 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 86 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 87 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 88 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 89 - "Как подключить свой модуль правил"
Cohesion: 0.13
Nodes (13): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить актуальность записи (+5 more)

### Community 90 - "amend"
Cohesion: 0.28
Nodes (15): required(), classify(), field(), add_areas(), amend(), apply(), assess_domain(), invalidate() (+7 more)

### Community 91 - "main"
Cohesion: 0.24
Nodes (9): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), project_language(), set_language(), show_context() (+1 more)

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

### Community 98 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 101 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 102 - "team_catalog"
Cohesion: 0.24
Nodes (9): Протокол адаптера, git(), index(), team_catalog(), local(), read(), register(), delivery() (+1 more)

### Community 103 - "Как команда обновляет методики"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 104 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), search()

### Community 105 - "techniques.py"
Cohesion: 0.39
Nodes (7): check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 106 - "Бюджет проекта"
Cohesion: 0.25
Nodes (8): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

### Community 107 - "message"
Cohesion: 0.39
Nodes (7): identifier(), latest_notice(), message(), notice_key(), notify(), positive(), Память, граф и сообщения

### Community 109 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 110 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 112 - "Модуль управления"
Cohesion: 0.40
Nodes (5): Как вести задачу, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 113 - "Как принять результат"
Cohesion: 0.40
Nodes (5): Как подключить свою методику, Как получить инструкцию, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 115 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 116 - "ADR-0026. Когда можно использовать прежние оценки"
Cohesion: 0.40
Nodes (5): ADR-0026. Когда можно использовать прежние оценки, Как действовать при изменениях, Примеры, Причина, Решение

### Community 117 - "Источники методик JEBIGA"
Cohesion: 0.40
Nodes (5): Интервью, Источники методик JEBIGA, Кадровая служба, Проверка фактов, Управление

### Community 118 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 119 - "ADR-0024. Полномочия и приёмка работ"
Cohesion: 0.50
Nodes (4): ADR-0024. Полномочия и приёмка работ, Последствия, Причина, Решение

### Community 120 - "Выполнение"
Cohesion: 0.67
Nodes (3): Выбор команды, Выполнение, Работа с задачей в чате

### Community 121 - "JEBIGA"
Cohesion: 0.67
Nodes (3): JEBIGA, Выбор действия, Язык

### Community 122 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 615 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `revision`, `Как подключить свой модуль правил`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `Разработка JEBIGA`, `extensions.md`, `test_knowledge.py`, `Память проекта, зависимости и сообщения`, `digest`, `__init__.py`, `Что меняют инструкции специалиста JEBIGA`, `context`, `Работа с JEBIGA`, `Что получилось на каждом этапе`, `JEBIGA`, `Кадровая служба команды`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.053737373737373736 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `manage_staff`, `method_sources.py`, `question`, `publications.py`, `connections.py`, `teams.py`, `governance.py`, `test_knowledge.py`, `digest`, `workspace.py`, `__init__.py`, `knowledge.py`, `re`, `text`, `monitor.py`, `qualification.py`, `proof`, `agent_brief`, `effectiveness.py`, `runtime.py`, `main`, `team_catalog`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Should `pathlib` be split into smaller, more focused modules?**
  _Cohesion score 0.1265597147950089 - nodes in this community are weakly interconnected._
- **Why does `Как проверить квалификацию исполнителя` connect `test_knowledge.py` to `README.md`, `knowledge.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._