# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2177 nodes · 6248 edges · 122 communities (95 shown, 27 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 328 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- checked
- TestReleases
- read_profile
- manage_staff
- question
- tempfile
- Registry
- publications.py
- plan.py
- teams.py
- TestWorkspace
- test_releases.py
- subprocess
- governance.py
- test_knowledge.py
- _api.py
- Effectiveness
- text
- json
- message
- EmployeeTests
- TestJEBIGA
- TestRuntime
- re
- project_trial.py
- monitor.py
- run
- digest
- ManagementTests
- TestQualification
- method
- Управление проектом
- __init__.py
- TestSelection
- role_comparison.py
- pathlib
- AdapterTests
- TestPublications
- PackageTests
- interview_benchmark.py
- README.md
- ProviderTests
- StaffMethods
- techniques.py
- profiles
- connections.py
- new_task
- interface
- TestBuildRelease
- agent_brief
- test_providers.py
- sys
- context
- Работа с JEBIGA
- argparse
- usage.md
- method-sources.md
- hashlib
- Кадровая служба команды
- method_sources.py
- TestBudget
- Модуль управления
- interview.py
- Как работает JEBIGA
- install_pack
- continuity/README.md
- counts
- plain
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Независимый аудит проекта
- Независимая проверка расчётов
- Как команда обновляет методики
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- brief
- language_prompt.py
- Разработка JEBIGA
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- ADR-0007. Выбор подключения и доступ к ключам API
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- Учебный пример. Как сократить очередь на выставку
- JEBIGA-NNN
- Как подключить модель сотруднику
- InvalidLanguageCode
- До переименования
- ADR-0001. Независимость JEBIGA Core от состава команды
- memory
- ADR-0027. Как выбрать объём проверки и оценить вклад участников
- TestAuditRules
- workshop/README.md
- grok.py
- Team
- unavailable
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- 0016-verification.md
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- qualifications
- summary
- Как запустить JEBIGA в своём чате
- Как принять результат
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Как испытать независимого аудитора
- chat-start.md

## God Nodes (most connected - your core abstractions)
1. `checked()` - 104 edges
2. `text()` - 79 edges
3. `digest()` - 69 edges
4. `TestReleases` - 59 edges
5. `method()` - 57 edges
6. `proof()` - 47 edges
7. `profiles()` - 44 edges
8. `check_path()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `1. Опишите задание` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/qualification.md → tests/test_knowledge.py
- `Как привязать разрешение к допуску` --references--> `decision()`  [INFERRED]
  .agents/skills/jebiga/references/qualification.md → tests/test_knowledge.py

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
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/portfolio.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/proportional.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (122 total, 27 thin omitted)

### Community 0 - "checked"
Cohesion: 0.17
Nodes (28): active_methods(), add_roles(), assign(), assignment_lock(), execute(), install_team(), language_tag(), legacy_context() (+20 more)

### Community 1 - "TestReleases"
Cohesion: 0.06
Nodes (19): Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью, Проверьте утверждение, Разделите высказывание на части, admit(), claim(), fact() (+11 more)

### Community 2 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 3 - "manage_staff"
Cohesion: 0.05
Nodes (46): api(), handle(), load(), install(), prepare(), gate(), before_brief(), before_result() (+38 more)

### Community 4 - "question"
Cohesion: 0.07
Nodes (38): Как выбрать кадровую методику, guide(), sources(), 1. Определите, что проверить, 2. Запросите подбор, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат (+30 more)

### Community 6 - "Registry"
Cohesion: 0.08
Nodes (13): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+5 more)

### Community 7 - "publications.py"
Cohesion: 0.12
Nodes (22): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+14 more)

### Community 8 - "plan.py"
Cohesion: 0.20
Nodes (21): assemble(), chapter(), current(), encode(), fields(), graph(), ids(), items() (+13 more)

### Community 9 - "teams.py"
Cohesion: 0.11
Nodes (24): validate(), build(), assign(), include(), describe(), listing(), manifest(), run() (+16 more)

### Community 12 - "subprocess"
Cohesion: 0.27
Nodes (3): handle(), handle(), settings()

### Community 13 - "governance.py"
Cohesion: 0.16
Nodes (30): gate(), admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions() (+22 more)

### Community 14 - "test_knowledge.py"
Cohesion: 0.07
Nodes (22): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 4. Передайте результаты исследования, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 3. Получите заключение (+14 more)

### Community 15 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 16 - "Effectiveness"
Cohesion: 0.21
Nodes (3): Effectiveness, assess(), ProjectTrialTests

### Community 17 - "text"
Cohesion: 0.11
Nodes (32): proposal(), run(), apply(), check(), encode(), fields(), propose(), render() (+24 more)

### Community 18 - "json"
Cohesion: 0.15
Nodes (19): check_report(), current(), decide(), finish(), materials(), prepare(), reviews(), run() (+11 more)

### Community 19 - "message"
Cohesion: 0.14
Nodes (17): Выбор команды, Выполнение, Работа с задачей в чате, Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления (+9 more)

### Community 22 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 23 - "re"
Cohesion: 0.16
Nodes (18): preview(), review_result(), calculation(), number(), calculations(), confirm(), directive(), document() (+10 more)

### Community 24 - "project_trial.py"
Cohesion: 0.05
Nodes (31): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка (+23 more)

### Community 25 - "monitor.py"
Cohesion: 0.08
Nodes (14): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор (+6 more)

### Community 26 - "run"
Cohesion: 0.22
Nodes (22): append(), history(), accept(), exam(), pending(), process(), run(), run_trial() (+14 more)

### Community 27 - "digest"
Cohesion: 0.17
Nodes (18): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), observed_issue() (+10 more)

### Community 29 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 30 - "method"
Cohesion: 0.06
Nodes (64): method(), audit, coordination, execution, fact_checking, Проверка причинного вывода, Проверка ответа модели и ссылок, Оценка уверенности в выводе (+56 more)

### Community 31 - "Управление проектом"
Cohesion: 0.17
Nodes (12): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка при сдаче, Проверка улучшений, Сборка, Согласование (+4 more)

### Community 32 - "__init__.py"
Cohesion: 0.06
Nodes (30): Расчёты и поручения, commands(), commands(), commands(), commands(), commands(), commands(), commands() (+22 more)

### Community 34 - "role_comparison.py"
Cohesion: 0.27
Nodes (6): briefs(), digest(), main(), observe(), prompt(), report()

### Community 40 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 41 - "README.md"
Cohesion: 0.15
Nodes (11): Как запустить, Как работает платформа, Как скачать, Лицензия, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции (+3 more)

### Community 44 - "techniques.py"
Cohesion: 0.39
Nodes (7): check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 45 - "profiles"
Cohesion: 0.06
Nodes (34): profiles(), methodology, jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer (+26 more)

### Community 46 - "connections.py"
Cohesion: 0.05
Nodes (58): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как привязать разрешение к допуску, Как проверить квалификацию исполнителя, Как снять задание с плана (+50 more)

### Community 47 - "new_task"
Cohesion: 0.15
Nodes (27): Протокол адаптера, catalog(), current_catalog(), describe(), extend_task(), extension_catalog(), git(), include_extensions() (+19 more)

### Community 48 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 50 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 52 - "sys"
Cohesion: 0.20
Nodes (3): add_catalog(), build(), snapshot()

### Community 53 - "context"
Cohesion: 0.14
Nodes (18): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA Core 0.23.0, Выпуски ролей, Модуль управления (+10 more)

### Community 55 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 56 - "argparse"
Cohesion: 0.31
Nodes (3): main(), packages(), render()

### Community 58 - "method-sources.md"
Cohesion: 0.11
Nodes (13): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите (+5 more)

### Community 59 - "hashlib"
Cohesion: 0.19
Nodes (16): active(), attachments(), changed_files(), evidence(), local_digest(), references(), source(), assess() (+8 more)

### Community 60 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (19): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий (+11 more)

### Community 61 - "method_sources.py"
Cohesion: 0.13
Nodes (12): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+4 more)

### Community 63 - "Модуль управления"
Cohesion: 0.29
Nodes (7): Как вести задачу, Как выбрать объём проверки, Как измерить вклад участников, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 64 - "interview.py"
Cohesion: 0.17
Nodes (23): required(), classify(), field(), add_areas(), amend(), apply(), assess_domain(), diagram() (+15 more)

### Community 65 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 66 - "install_pack"
Cohesion: 0.39
Nodes (7): check_conflicts(), install_pack(), installed_entries(), project_extensions(), read_pack(), unique_fields(), version_key()

### Community 67 - "continuity/README.md"
Cohesion: 0.08
Nodes (26): Выставка, Планетарий, Пункт выдачи, Что можно выпускать?, Если решение устарело после проверки, Протокол сравнения на проектах с изменениями, Условия, Что считаем успехом (+18 more)

### Community 68 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 69 - "plain"
Cohesion: 0.47
Nodes (6): citation(), inline(), replace(), plain(), render(), label()

### Community 70 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 71 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 72 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 73 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 74 - "Как команда обновляет методики"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 75 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 76 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 77 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 78 - "brief"
Cohesion: 0.08
Nodes (25): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, brief(), ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры (+17 more)

### Community 80 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 81 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 82 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 83 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 84 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 85 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 86 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 87 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 88 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 89 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 90 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 91 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 92 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 94 - "До переименования"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, До переименования, Журнал изменений JEBIGA

### Community 95 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 96 - "memory"
Cohesion: 0.13
Nodes (18): require_refs(), publish(), Basis, entry(), latest(), memory(), described(), reference() (+10 more)

### Community 97 - "ADR-0027. Как выбрать объём проверки и оценить вклад участников"
Cohesion: 0.33
Nodes (6): ADR-0027. Как выбрать объём проверки и оценить вклад участников, Границы автоматической приёмки, Примеры, Причина, Решение, Учёт затрат

### Community 99 - "workshop/README.md"
Cohesion: 0.33
Nodes (5): Как оценивали ответ, Как проверить цифры, Стоит ли проводить мастерскую на фестивале, Что изменилось благодаря проверкам, Что получили участники

### Community 102 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 103 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 104 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 105 - "0016-verification.md"
Cohesion: 0.08
Nodes (23): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение, ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина (+15 more)

### Community 106 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 107 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 108 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 109 - "qualifications"
Cohesion: 0.15
Nodes (10): resolve(), platform(), qualifications(), received(), ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина (+2 more)

### Community 112 - "Как запустить JEBIGA в своём чате"
Cohesion: 0.40
Nodes (5): Если чат открывает локальный проект, Если чат принимает ZIP и выполняет Python, Если чат принимает только текст, Как запустить JEBIGA в своём чате, Когда нужен отдельный ключ

### Community 114 - "Как принять результат"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 116 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 117 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 118 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 119 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 120 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 121 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 125 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 648 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `manage_staff`, `question`, `publications.py`, `plan.py`, `teams.py`, `governance.py`, `text`, `json`, `re`, `monitor.py`, `run`, `digest`, `Управление проектом`, `__init__.py`, `connections.py`, `new_task`, `agent_brief`, `install_pack`, `memory`, `qualifications`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.05635964912280702 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `brief` to `__init__.py`, `memory`, `continuity/README.md`, `manage_staff`, `qualifications`, `connections.py`, `test_knowledge.py`, `Как запустить JEBIGA в своём чате`, `text`, `Разработка JEBIGA`, `message`, `context`, `monitor.py`, `run`, `Кадровая служба команды`, `До переименования`, `Управление проектом`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Should `read_profile` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `Как проверить квалификацию исполнителя` connect `connections.py` to `usage.md`, `brief`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._