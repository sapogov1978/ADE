# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1858 nodes · 5406 edges · 116 communities (96 shown, 20 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 301 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- checked
- TestReleases
- interview.py
- question
- publications.py
- __init__.py
- pathlib
- governance.py
- Registry
- json
- workspace.py
- _api.py
- text
- knowledge.py
- plan.py
- Roster
- TestJEBIGA
- TestRuntime
- runtime.py
- teams.py
- Как собрать документы проекта
- connections.py
- digest
- EmployeeTests
- ManagementTests
- commands
- effectiveness.py
- TestWorkspace
- editions.py
- Effectiveness
- README.md
- TestBudget
- TestQualification
- TestSelection
- build_release.py
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- brief
- ADR-0005. Границы Core, общая память и обмен данными
- interface
- TestBuildRelease
- TransportTests
- Работа с JEBIGA
- Подбор нескольких сотрудников
- portfolio.py
- Как работает JEBIGA
- runtime.md
- tomllib
- method
- Методологии
- Источники методик JEBIGA
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как подключить свой модуль правил
- StaffMethods
- platform
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как создать и подключить свой адаптер
- Сотрудники проекта и назначения в команду
- history
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- profiles
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- Как команда обновляет методики
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- agent_brief
- ADR-0001. Независимость JEBIGA Core от состава команды
- Как команда управляет проектом
- compose.py
- main
- revision
- Team
- read_profile
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0021. Подбор сотрудников для связанных работ
- monitor.py
- jebiga.py
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0023. Оценка решений кадровой службы
- Как испытать независимого аудитора
- TestAuditRules
- fact_checks.py
- practice.py
- describe
- hashlib
- techniques.py
- JEBIGA
- language_prompt.py
- Журнал изменений JEBIGA
- Модуль управления
- management_practice
- Как проходит интервью

## God Nodes (most connected - your core abstractions)
1. `checked()` - 98 edges
2. `text()` - 64 edges
3. `digest()` - 58 edges
4. `TestReleases` - 55 edges
5. `method()` - 47 edges
6. `profiles()` - 41 edges
7. `check_path()` - 37 edges
8. `proof()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Проверьте утверждение` --references--> `checked()`  [INFERRED]
  components/interview/methods/interview/fact_checking.md → .agents/skills/jebiga/scripts/teams.py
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
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (116 total, 20 thin omitted)

### Community 0 - "checked"
Cohesion: 0.21
Nodes (24): active_methods(), add_roles(), assign(), extend_task(), install_pack(), installed_entries(), latest_version(), legacy_context() (+16 more)

### Community 1 - "TestReleases"
Cohesion: 0.06
Nodes (15): run(), TestAudit, TestComposition, page(), proposal(), seed(), TestChanges, fetch() (+7 more)

### Community 2 - "interview.py"
Cohesion: 0.17
Nodes (23): Как включить сверку, required(), classify(), field(), add_areas(), affected(), amend(), apply() (+15 more)

### Community 3 - "question"
Cohesion: 0.05
Nodes (51): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Как выбрать кадровую методику, guide() (+43 more)

### Community 4 - "publications.py"
Cohesion: 0.13
Nodes (21): amount(), display(), forecast(), Ledger, quantities(), block_html(), budget_html(), cards() (+13 more)

### Community 5 - "__init__.py"
Cohesion: 0.10
Nodes (34): api(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, load(), Directory (+26 more)

### Community 6 - "pathlib"
Cohesion: 0.14
Nodes (3): invoke(), build(), snapshot()

### Community 7 - "governance.py"
Cohesion: 0.13
Nodes (31): Расчёты и поручения, admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions() (+23 more)

### Community 8 - "Registry"
Cohesion: 0.09
Nodes (14): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+6 more)

### Community 9 - "json"
Cohesion: 0.12
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 10 - "workspace.py"
Cohesion: 0.16
Nodes (24): Как передать результат, publish(), dependencies(), analyse(), Basis, commands(), database(), delivery() (+16 more)

### Community 11 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 12 - "text"
Cohesion: 0.17
Nodes (18): Создание, plan(), review_result(), text(), calculation(), calculations(), confirm(), directive() (+10 more)

### Community 13 - "knowledge.py"
Cohesion: 0.24
Nodes (20): append(), accept(), exam(), examine(), pending(), process(), run(), run_trial() (+12 more)

### Community 14 - "plan.py"
Cohesion: 0.22
Nodes (19): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+11 more)

### Community 15 - "Roster"
Cohesion: 0.13
Nodes (8): alternative(), combinations(), search(), match(), now(), permission(), Roster, same_method()

### Community 17 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 18 - "runtime.py"
Cohesion: 0.27
Nodes (13): commands(), blocked(), commands(), describe(), discover(), manage(), path_for(), profile() (+5 more)

### Community 19 - "teams.py"
Cohesion: 0.25
Nodes (12): validate(), validate(), validate_team(), catalog(), field(), from_archive(), read(), from_folder() (+4 more)

### Community 20 - "Как собрать документы проекта"
Cohesion: 0.09
Nodes (14): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+6 more)

### Community 21 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 22 - "digest"
Cohesion: 0.15
Nodes (16): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+8 more)

### Community 25 - "commands"
Cohesion: 0.23
Nodes (12): commands(), commands(), commands(), commands(), commands(), result_options(), commands(), commands() (+4 more)

### Community 26 - "effectiveness.py"
Cohesion: 0.23
Nodes (12): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), record() (+4 more)

### Community 28 - "editions.py"
Cohesion: 0.23
Nodes (10): Согласование, apply(), check(), encode(), fields(), propose(), render(), resolve() (+2 more)

### Community 30 - "README.md"
Cohesion: 0.23
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 34 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 37 - "Разработка JEBIGA"
Cohesion: 0.10
Nodes (12): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик, Проверка универсальности (+4 more)

### Community 38 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 41 - "brief"
Cohesion: 0.07
Nodes (31): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность (+23 more)

### Community 42 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 43 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 47 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 48 - "Подбор нескольких сотрудников"
Cohesion: 0.40
Nodes (5): Как закрыть независимую проверку, Как поступить по результатам подбора, Как указать область поиска, От задания к составу, Подбор нескольких сотрудников

### Community 49 - "portfolio.py"
Cohesion: 0.13
Nodes (10): Что спрашивать у заказчика, alert(), assess(), assignments(), deliver(), impact(), project(), qualifications() (+2 more)

### Community 50 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 51 - "runtime.md"
Cohesion: 0.25
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 52 - "tomllib"
Cohesion: 0.16
Nodes (4): main(), packages(), render(), add_catalog()

### Community 53 - "method"
Cohesion: 0.09
Nodes (41): method(), management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+33 more)

### Community 54 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 55 - "Источники методик JEBIGA"
Cohesion: 0.50
Nodes (4): Интервью, Источники методик JEBIGA, Кадровая служба, Управление

### Community 56 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 57 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+2 more)

### Community 59 - "platform"
Cohesion: 0.25
Nodes (7): platform(), ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 60 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 61 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 62 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Установка

### Community 63 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 64 - "history"
Cohesion: 0.18
Nodes (12): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Сборка, Управление проектом, Две области памяти, Как проверить основание перед действием (+4 more)

### Community 65 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 66 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 67 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 68 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 69 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 70 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 71 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 72 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 73 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 74 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 75 - "Как команда обновляет методики"
Cohesion: 0.29
Nodes (7): Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Что поручить в чате, changes(), excerpt()

### Community 76 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 77 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 78 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 79 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 80 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 81 - "compose.py"
Cohesion: 0.14
Nodes (10): build(), assign(), include(), listing(), manifest(), run(), source(), read() (+2 more)

### Community 82 - "main"
Cohesion: 0.15
Nodes (15): Как добавить методологию, Как получить инструкцию, assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), open_task() (+7 more)

### Community 83 - "revision"
Cohesion: 0.13
Nodes (17): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, Где нужен протокол, Границы проверки, Зачем нужны два сотрудника (+9 more)

### Community 85 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 86 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 87 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 88 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 89 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 90 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 91 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 92 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 93 - "monitor.py"
Cohesion: 0.09
Nodes (10): handle(), Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report() (+2 more)

### Community 94 - "jebiga.py"
Cohesion: 0.22
Nodes (15): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), index(), install_team() (+7 more)

### Community 95 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 96 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 97 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 98 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 99 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 100 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 101 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 102 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 104 - "fact_checks.py"
Cohesion: 0.21
Nodes (12): attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest(), plain() (+4 more)

### Community 105 - "practice.py"
Cohesion: 0.26
Nodes (11): check(), exact(), get(), grant(), link(), run(), summary(), template() (+3 more)

### Community 106 - "describe"
Cohesion: 0.22
Nodes (13): describe(), audit, coordination, engineering, execution, finance, marketing, methodology (+5 more)

### Community 107 - "hashlib"
Cohesion: 0.24
Nodes (11): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), method(), method_context(), method_file() (+3 more)

### Community 108 - "techniques.py"
Cohesion: 0.33
Nodes (9): main(), catalog(), check(), focus_keys(), known(), read(), recommend(), text() (+1 more)

### Community 109 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 111 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 112 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 113 - "management_practice"
Cohesion: 0.50
Nodes (4): leadership, management_practice, jebiga_executive_manager, jebiga_project_manager

### Community 115 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 530 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `question`, `publications.py`, `__init__.py`, `governance.py`, `workspace.py`, `text`, `knowledge.py`, `plan.py`, `Roster`, `runtime.py`, `teams.py`, `connections.py`, `digest`, `editions.py`, `portfolio.py`, `agent_brief`, `compose.py`, `main`, `revision`, `monitor.py`, `jebiga.py`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.059025394646533974 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `brief` to `history`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `question`, `__init__.py`, `Разработка JEBIGA`, `workspace.py`, `Как команда обновляет методики`, `knowledge.py`, `Работа с JEBIGA`, `Как подключить свой модуль правил`, `editions.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.05372405372405373 - nodes in this community are weakly interconnected._
- **Why does `TestReleases` connect `TestReleases` to `json`, `question`, `Effectiveness`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._