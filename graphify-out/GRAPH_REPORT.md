# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1706 nodes · 5017 edges · 99 communities (81 shown, 18 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 286 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- jebiga.py
- amend
- Roster
- question
- method
- publications.py
- connections.py
- _api.py
- Registry
- workspace.py
- text
- knowledge.py
- plan.py
- governance.py
- TestJEBIGA
- TestRuntime
- techniques.py
- json
- EmployeeTests
- ManagementTests
- Как собрать документы проекта
- TestWorkspace
- qualification.py
- pathlib
- digest
- TestBudget
- TestQualification
- profiles
- audit.py
- Работа с JEBIGA
- runtime.py
- AdapterTests
- TestPublications
- Разработка JEBIGA
- interview_benchmark.py
- checked
- ProviderTests
- README.md
- interface
- teams.py
- TestBuildRelease
- agent_brief
- TransportTests
- TestAuditRules
- context
- Кадровая служба команды
- fact_checks.py
- __init__.py
- ADR-0013. Подключаемые методологии управления
- Память проекта, зависимости и сообщения
- Как подключить свой модуль правил
- Как работает JEBIGA
- extensions.md
- revision
- interview.py
- read_profile
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- proof
- Сотрудники проекта и назначения в команду
- Как команда обновляет методики
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- language_prompt.py
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- JEBIGA-NNN
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- Журнал изменений JEBIGA
- monitor.py
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0005. Границы Core, общая память и обмен данными
- Как команда управляет проектом
- Team
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0015. Оценка эффективности и улучшение работы
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0014. Управление исполнением и отклонениями
- plan/README.md
- Модуль управления
- Как принять результат
- InvalidLanguageCode
- Как испытать независимого аудитора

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
- `Разделите высказывание на части` --references--> `basis()`  [INFERRED]
  components/interview/methods/interview/fact_checking.md → .agents/skills/jebiga/scripts/workspace.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py
- `Интерфейс 1` --references--> `instructions()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/verification.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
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

## Communities (99 total, 18 thin omitted)

### Community 0 - "TestReleases"
Cohesion: 0.06
Nodes (14): run(), TestAudit, TestComposition, page(), proposal(), seed(), TestChanges, fetch() (+6 more)

### Community 1 - "jebiga.py"
Cohesion: 0.20
Nodes (25): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), include_extensions(), index() (+17 more)

### Community 2 - "amend"
Cohesion: 0.29
Nodes (14): required(), classify(), field(), add_areas(), amend(), apply(), assess_domain(), invalidate() (+6 more)

### Community 3 - "Roster"
Cohesion: 0.15
Nodes (5): commands(), now(), permission(), Roster, same_method()

### Community 4 - "question"
Cohesion: 0.06
Nodes (44): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, 1. Определите, что проверить, 2. Запросите подбор (+36 more)

### Community 5 - "method"
Cohesion: 0.06
Nodes (47): build(), assign(), include(), commands(), describe(), listing(), manifest(), run() (+39 more)

### Community 6 - "publications.py"
Cohesion: 0.09
Nodes (30): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+22 more)

### Community 7 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 8 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 9 - "Registry"
Cohesion: 0.17
Nodes (4): Registry, failures(), Requirements, visit()

### Community 10 - "workspace.py"
Cohesion: 0.15
Nodes (25): publish(), dependencies(), received(), analyse(), Basis, commands(), database(), delivery() (+17 more)

### Community 11 - "text"
Cohesion: 0.20
Nodes (20): assess(), preview(), propose(), run(), review_result(), text(), calculation(), calculations() (+12 more)

### Community 12 - "knowledge.py"
Cohesion: 0.18
Nodes (27): Как проверить изменение вручную, Заявка и решение, append(), history(), accept(), brief(), catalog(), exam() (+19 more)

### Community 13 - "plan.py"
Cohesion: 0.20
Nodes (20): check_basis(), assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+12 more)

### Community 14 - "governance.py"
Cohesion: 0.25
Nodes (13): portfolio(), active(), catalog(), current(), gate(), has_project_facts(), leaders(), phase() (+5 more)

### Community 16 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 17 - "techniques.py"
Cohesion: 0.19
Nodes (14): main(), refresh(), report(), run(), check(), trial(), catalog(), check() (+6 more)

### Community 18 - "json"
Cohesion: 0.14
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 21 - "Как собрать документы проекта"
Cohesion: 0.11
Nodes (12): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+4 more)

### Community 23 - "qualification.py"
Cohesion: 0.11
Nodes (24): commands(), commands(), commands(), commands(), commands(), result_options(), commands(), commands() (+16 more)

### Community 24 - "pathlib"
Cohesion: 0.11
Nodes (6): main(), packages(), render(), add_catalog(), build(), snapshot()

### Community 25 - "digest"
Cohesion: 0.09
Nodes (26): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Расчёты и поручения, Сборка, Согласование, Управление проектом (+18 more)

### Community 28 - "profiles"
Cohesion: 0.07
Nodes (27): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+19 more)

### Community 29 - "audit.py"
Cohesion: 0.18
Nodes (15): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+7 more)

### Community 30 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 31 - "runtime.py"
Cohesion: 0.15
Nodes (21): Если подключение не работает, Как добавить методологию, Как получить инструкцию, commands(), blocked(), commands(), describe(), discover() (+13 more)

### Community 35 - "Разработка JEBIGA"
Cohesion: 0.09
Nodes (14): Что спрашивать у заказчика, Как выбрать методику, Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка источников методик (+6 more)

### Community 36 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 37 - "checked"
Cohesion: 0.18
Nodes (22): active_methods(), add_roles(), assign(), assignment_lock(), execute(), language_tag(), legacy_context(), load_policy() (+14 more)

### Community 39 - "README.md"
Cohesion: 0.18
Nodes (14): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Интервью, Источники методик JEBIGA, Управление, Как запустить, Как работает платформа (+6 more)

### Community 40 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 41 - "teams.py"
Cohesion: 0.15
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 43 - "agent_brief"
Cohesion: 0.21
Nodes (22): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+14 more)

### Community 47 - "context"
Cohesion: 0.07
Nodes (33): Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание, Установка (+25 more)

### Community 48 - "Кадровая служба команды"
Cohesion: 0.25
Nodes (8): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление, Повторная проверка

### Community 49 - "fact_checks.py"
Cohesion: 0.17
Nodes (16): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, attachments(), changed_files(), citation() (+8 more)

### Community 50 - "__init__.py"
Cohesion: 0.11
Nodes (28): load(), Directory, before_brief(), before_result(), check_team_methods(), dispatch(), latest_methods(), manage_staff() (+20 more)

### Community 51 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 52 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 53 - "Как подключить свой модуль правил"
Cohesion: 0.15
Nodes (12): api(), handle(), Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи (+4 more)

### Community 54 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 55 - "extensions.md"
Cohesion: 0.17
Nodes (9): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+1 more)

### Community 56 - "revision"
Cohesion: 0.14
Nodes (18): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, git(), install_team(), revision() (+10 more)

### Community 57 - "interview.py"
Cohesion: 0.18
Nodes (18): assess(), diagram(), document_matches(), encode(), expert_admission(), main(), method(), method_context() (+10 more)

### Community 58 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 59 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 60 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 61 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 62 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 63 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 64 - "proof"
Cohesion: 0.24
Nodes (12): admission(), binding(), doc_task_keys(), experiment(), order(), positions(), positive(), prepare() (+4 more)

### Community 65 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 66 - "Как команда обновляет методики"
Cohesion: 0.29
Nodes (7): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 67 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.33
Nodes (6): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ, Решение

### Community 68 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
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

### Community 73 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 74 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 75 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 76 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 77 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 78 - "monitor.py"
Cohesion: 0.11
Nodes (5): Document, fetch(), fingerprint(), NoRedirect, verify()

### Community 79 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 80 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.33
Nodes (6): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 81 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 83 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 84 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 85 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 86 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 87 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 88 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 89 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 90 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 91 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 92 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 93 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 94 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 95 - "Как принять результат"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 98 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 487 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `jebiga.py`, `Roster`, `question`, `method`, `publications.py`, `connections.py`, `workspace.py`, `text`, `knowledge.py`, `plan.py`, `governance.py`, `qualification.py`, `digest`, `audit.py`, `runtime.py`, `teams.py`, `agent_brief`, `__init__.py`, `revision`, `proof`, `monitor.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.062421972534332085 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `knowledge.py` to `Разработка JEBIGA`, `question`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `workspace.py`, `context`, `Кадровая служба команды`, `Память проекта, зависимости и сообщения`, `Как подключить свой модуль правил`, `extensions.md`, `digest`, `Работа с JEBIGA`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.06347469220246238 - nodes in this community are weakly interconnected._
- **Why does `reviewed()` connect `json` to `TestReleases`, `TestRuntime`, `EmployeeTests`, `TestWorkspace`, `TestBudget`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._