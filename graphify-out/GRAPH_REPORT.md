# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1899 nodes · 5562 edges · 116 communities (92 shown, 24 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 309 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- jebiga.py
- TestReleases
- interview.py
- question
- compose.py
- __init__.py
- publications.py
- Registry
- governance.py
- Roster
- json
- pathlib
- _api.py
- TestService
- workspace.py
- method_sources.py
- text
- plan.py
- knowledge.py
- TestJEBIGA
- TestRuntime
- connections.py
- runtime.py
- effectiveness.py
- method
- Effectiveness
- EmployeeTests
- monitor.py
- ManagementTests
- TestQualification
- TestWorkspace
- TestBudget
- digest
- qualification.py
- editions.py
- portfolio.py
- TestSelection
- checked
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- ProviderTests
- StaffMethods
- interface
- teams.py
- TestBuildRelease
- TestFigures
- TransportTests
- context
- README.md
- Работа с JEBIGA
- .staffed_project
- amend
- pending
- 0021-staff-selection.md
- fact_checks.py
- development.py
- decision
- techniques.py
- Как работает JEBIGA
- Как создать и подключить свой адаптер
- extensions.md
- profiles
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- management_methods
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Как подключить свой модуль правил
- Сотрудники проекта и назначения в команду
- Как команда обновляет методики
- brief
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- agent_brief
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- TestAudit
- JEBIGA-NNN
- read_profile
- Справочник подключений JEBIGA
- history
- page
- ADR-0001. Независимость JEBIGA Core от состава команды
- field
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- TestComposition
- Как принять результат
- describe
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Источники методик JEBIGA
- plan/README.md
- Как проходит интервью
- team_catalog
- template
- ADR-0005. Границы Core, общая память и обмен данными
- language_prompt.py
- ADR-0016. Проверка оснований, расчётов и полномочий
- add_catalog
- InvalidLanguageCode
- Как испытать независимого аудитора

## God Nodes (most connected - your core abstractions)
1. `checked()` - 101 edges
2. `text()` - 68 edges
3. `digest()` - 61 edges
4. `TestReleases` - 57 edges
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

## Communities (116 total, 24 thin omitted)

### Community 0 - "jebiga.py"
Cohesion: 0.20
Nodes (26): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), git(), include_extensions(), index() (+18 more)

### Community 1 - "TestReleases"
Cohesion: 0.14
Nodes (3): next_version(), TestReleases, commands()

### Community 2 - "interview.py"
Cohesion: 0.19
Nodes (18): assess(), diagram(), document_matches(), encode(), expert_admission(), main(), method(), method_context() (+10 more)

### Community 3 - "question"
Cohesion: 0.05
Nodes (53): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+45 more)

### Community 4 - "compose.py"
Cohesion: 0.23
Nodes (9): build(), assign(), include(), listing(), manifest(), run(), source(), read() (+1 more)

### Community 5 - "__init__.py"
Cohesion: 0.12
Nodes (25): api(), Directory, before_brief(), before_result(), check_team_methods(), dispatch(), latest_methods(), manage_staff() (+17 more)

### Community 6 - "publications.py"
Cohesion: 0.10
Nodes (28): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+20 more)

### Community 7 - "Registry"
Cohesion: 0.13
Nodes (5): Registry, failures(), Requirements, visit(), basis()

### Community 8 - "governance.py"
Cohesion: 0.14
Nodes (29): admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions(), positive() (+21 more)

### Community 9 - "Roster"
Cohesion: 0.11
Nodes (8): alternative(), combinations(), search(), match(), now(), permission(), Roster, same_method()

### Community 10 - "json"
Cohesion: 0.12
Nodes (5): handle(), handle(), settings(), method_report(), TestAuditRules

### Community 11 - "pathlib"
Cohesion: 0.10
Nodes (4): save(), reviewed(), build(), snapshot()

### Community 12 - "_api.py"
Cohesion: 0.08
Nodes (17): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+9 more)

### Community 13 - "TestService"
Cohesion: 0.30
Nodes (3): run(), proposal(), TestService

### Community 14 - "workspace.py"
Cohesion: 0.16
Nodes (24): publish(), received(), analyse(), Basis, commands(), database(), delivery(), entry() (+16 more)

### Community 15 - "method_sources.py"
Cohesion: 0.15
Nodes (10): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+2 more)

### Community 16 - "text"
Cohesion: 0.18
Nodes (20): plan(), assess(), propose(), review_result(), text(), calculation(), calculations(), confirm() (+12 more)

### Community 17 - "plan.py"
Cohesion: 0.25
Nodes (16): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+8 more)

### Community 18 - "knowledge.py"
Cohesion: 0.21
Nodes (21): append(), accept(), catalog(), exam(), examine(), process(), run(), run_trial() (+13 more)

### Community 20 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 21 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 22 - "runtime.py"
Cohesion: 0.16
Nodes (21): Как добавить методологию, Как получить инструкцию, commands(), blocked(), commands(), describe(), discover(), dispatch() (+13 more)

### Community 23 - "effectiveness.py"
Cohesion: 0.19
Nodes (14): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), record() (+6 more)

### Community 24 - "method"
Cohesion: 0.17
Nodes (22): method(), recruiting, Проверка устойчивости агентной сущности, Комплексное испытание кандидатов, Слепое сравнение кандидатов, Проверка общих причин отказа команды, Репетиция передачи незавершённой работы, Разбор критического отказа (+14 more)

### Community 27 - "monitor.py"
Cohesion: 0.09
Nodes (7): handle(), Document, download(), public(), Redirect, check(), trial()

### Community 29 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 32 - "digest"
Cohesion: 0.18
Nodes (18): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+10 more)

### Community 33 - "qualification.py"
Cohesion: 0.10
Nodes (26): commands(), commands(), commands(), commands(), commands(), commands(), result_options(), commands() (+18 more)

### Community 34 - "editions.py"
Cohesion: 0.16
Nodes (14): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, Согласование, apply(), check() (+6 more)

### Community 35 - "portfolio.py"
Cohesion: 0.14
Nodes (14): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Расчёты и поручения, Сборка, Управление проектом, Что спрашивать у заказчика (+6 more)

### Community 37 - "checked"
Cohesion: 0.16
Nodes (26): active_methods(), add_roles(), assign(), assignment_lock(), execute(), extend_task(), language_tag(), legacy_context() (+18 more)

### Community 40 - "Разработка JEBIGA"
Cohesion: 0.10
Nodes (12): Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик, Проверка универсальности (+4 more)

### Community 41 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 44 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 45 - "teams.py"
Cohesion: 0.15
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 49 - "context"
Cohesion: 0.08
Nodes (28): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом (+20 more)

### Community 51 - "README.md"
Cohesion: 0.25
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 52 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 56 - "amend"
Cohesion: 0.35
Nodes (13): required(), classify(), field(), add_areas(), amend(), apply(), assess_domain(), invalidate() (+5 more)

### Community 57 - "pending"
Cohesion: 0.09
Nodes (26): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку (+18 more)

### Community 58 - "0021-staff-selection.md"
Cohesion: 0.13
Nodes (13): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение, ADR-0023. Оценка решений кадровой службы, Последствия, Причина (+5 more)

### Community 59 - "fact_checks.py"
Cohesion: 0.23
Nodes (12): attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest(), plain() (+4 more)

### Community 60 - "development.py"
Cohesion: 0.43
Nodes (4): install(), prepare(), proposal(), run()

### Community 61 - "decision"
Cohesion: 0.28
Nodes (9): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+1 more)

### Community 62 - "techniques.py"
Cohesion: 0.21
Nodes (10): check(), focus_keys(), known(), read(), recommend(), text(), words(), main() (+2 more)

### Community 63 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 64 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 65 - "extensions.md"
Cohesion: 0.26
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 66 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 67 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 68 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 69 - "management_methods"
Cohesion: 0.09
Nodes (23): leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean, Lean Six Sigma (+15 more)

### Community 70 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 71 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 72 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+2 more)

### Community 73 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 74 - "Как команда обновляет методики"
Cohesion: 0.11
Nodes (17): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, changes() (+9 more)

### Community 75 - "brief"
Cohesion: 0.08
Nodes (26): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, brief(), 2026-12-21, 2026-12-22, 2026-12-23 (+18 more)

### Community 76 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 77 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 78 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 79 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 80 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 81 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 82 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 84 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 85 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 86 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 87 - "history"
Cohesion: 0.18
Nodes (12): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, Две области памяти, Как передать результат, Как проверить основание перед действием (+4 more)

### Community 88 - "page"
Cohesion: 0.23
Nodes (6): page(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 89 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 90 - "field"
Cohesion: 0.27
Nodes (6): field(), from_archive(), read(), load(), manifest(), Team

### Community 91 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 92 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 93 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 94 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 95 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 97 - "Как принять результат"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 98 - "describe"
Cohesion: 0.22
Nodes (13): describe(), audit, coordination, engineering, execution, finance, marketing, methodology (+5 more)

### Community 99 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 100 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 101 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 102 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 103 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 104 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 105 - "Источники методик JEBIGA"
Cohesion: 0.50
Nodes (4): Интервью, Источники методик JEBIGA, Кадровая служба, Управление

### Community 106 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 107 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 108 - "team_catalog"
Cohesion: 0.32
Nodes (7): Протокол адаптера, team_catalog(), local(), read(), register(), from_folder(), Как пополнить каталог

### Community 110 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 112 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 115 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 541 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `jebiga.py`, `question`, `compose.py`, `__init__.py`, `publications.py`, `governance.py`, `Roster`, `pathlib`, `workspace.py`, `text`, `plan.py`, `knowledge.py`, `connections.py`, `runtime.py`, `monitor.py`, `digest`, `qualification.py`, `editions.py`, `portfolio.py`, `teams.py`, `development.py`, `agent_brief`, `field`, `team_catalog`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.1361344537815126 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `brief` to `editions.py`, `portfolio.py`, `question`, `Разработка JEBIGA`, `Как подключить свой модуль правил`, `Как команда обновляет методики`, `context`, `knowledge.py`, `history`, `pending`, `decision`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.051425899953249185 - nodes in this community are weakly interconnected._
- **Why does `reviewed()` connect `pathlib` to `TestReleases`, `json`, `TestService`, `TestRuntime`, `EmployeeTests`, `TestWorkspace`, `TestBudget`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._