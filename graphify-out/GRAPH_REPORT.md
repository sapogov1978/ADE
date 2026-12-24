# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1976 nodes · 5804 edges · 126 communities (100 shown, 26 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 321 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- TestReleases
- checked
- adapter_catalog.py
- question
- relative
- publications.py
- Registry
- interview.py
- pathlib
- manage_staff
- knowledge.py
- governance.py
- json
- TestService
- _api.py
- __init__.py
- text
- workspace.py
- commands
- TestJEBIGA
- TestRuntime
- effectiveness.py
- tomllib
- method_sources.py
- Как собрать документы проекта
- Effectiveness
- EmployeeTests
- ManagementTests
- TestQualification
- TestWorkspace
- practice.py
- plan.py
- method
- proof
- fact_checks.py
- portfolio.py
- TestSelection
- profiles
- AdapterTests
- TestPublications
- editions.py
- PackageTests
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- teams.py
- TransportTests
- context
- runtime.py
- TestFigures
- extensions.md
- fact-checking.md
- ADR-0017. Актуальность решений и границы вопросов заказчику
- Работа с JEBIGA
- README.md
- Разработка JEBIGA
- Кадровая служба команды
- ADR-0023. Оценка решений кадровой службы
- Как работает JEBIGA
- new_task
- hashlib
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- .run_cli
- StaffMethods
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Методики кадровой службы
- decision
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений
- Методики интервью и проверка работы аналитика
- Как команда управляет проектом
- Как JEBIGA подбирает команду
- plan/README.md
- JEBIGA-NNN
- Как подключить модель сотруднику
- Справочник подключений JEBIGA
- Память проекта, зависимости и сообщения
- Журнал изменений JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- agent_brief
- snapshot
- read_profile
- Независимая проверка расчётов
- Team
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0021. Подбор сотрудников для связанных работ
- digest
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Как испытать независимого аудитора
- test_knowledge.py
- test_facts.py
- counts
- Как команда обновляет методики
- selection.py
- Как создать и подключить свой адаптер
- team_catalog
- TestAudit
- Document
- grok.py
- Независимый аудит проекта
- language_prompt.py
- unavailable
- check
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- ADR-0020. Уведомления об изменении методик и оценка влияния на проекты
- TestComposition
- ADR-0024. Полномочия и приёмка работ
- InvalidLanguageCode

## God Nodes (most connected - your core abstractions)
1. `checked()` - 102 edges
2. `text()` - 76 edges
3. `digest()` - 64 edges
4. `TestReleases` - 58 edges
5. `method()` - 57 edges
6. `profiles()` - 44 edges
7. `proof()` - 41 edges
8. `check_path()` - 37 edges
9. `agent_brief()` - 36 edges
10. `main()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Интервью прежних версий` --references--> `history()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/policy/editions.py
- `Два способа выдачи` --references--> `brief()`  [INFERRED]
  docs/adr/0006-runtime-adapters.md → .agents/skills/jebiga/scripts/policy/knowledge.py
- `Среды исполнения` --references--> `brief()`  [INFERRED]
  docs/core.md → .agents/skills/jebiga/scripts/policy/knowledge.py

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

## Communities (126 total, 26 thin omitted)

### Community 1 - "checked"
Cohesion: 0.19
Nodes (25): active_methods(), add_roles(), assign(), assignment_lock(), execute(), install_team(), language_tag(), legacy_context() (+17 more)

### Community 2 - "adapter_catalog.py"
Cohesion: 0.31
Nodes (8): commands(), discover(), entry(), load(), manage(), metadata(), path_for(), commands()

### Community 3 - "question"
Cohesion: 0.08
Nodes (32): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Разберите результат, Замечания и повторное согласование, Запись (+24 more)

### Community 4 - "relative"
Cohesion: 0.15
Nodes (15): validate(), build(), assign(), include(), read(), validate(), validate_team(), register() (+7 more)

### Community 5 - "publications.py"
Cohesion: 0.12
Nodes (22): amount(), display(), forecast(), Ledger, quantities(), manage_budget(), block_html(), budget_html() (+14 more)

### Community 6 - "Registry"
Cohesion: 0.10
Nodes (12): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+4 more)

### Community 7 - "interview.py"
Cohesion: 0.23
Nodes (20): required(), classify(), field(), add_areas(), amend(), apply(), assess(), assess_domain() (+12 more)

### Community 9 - "manage_staff"
Cohesion: 0.17
Nodes (5): manage_staff(), match(), now(), permission(), Roster

### Community 10 - "knowledge.py"
Cohesion: 0.14
Nodes (28): Заявка и решение, append(), history(), accept(), alert(), brief(), catalog(), exam() (+20 more)

### Community 11 - "governance.py"
Cohesion: 0.14
Nodes (28): admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions(), positive() (+20 more)

### Community 12 - "json"
Cohesion: 0.12
Nodes (5): handle(), handle(), settings(), method_report(), TestAuditRules

### Community 13 - "TestService"
Cohesion: 0.26
Nodes (3): proposal(), TestService, next_version()

### Community 14 - "_api.py"
Cohesion: 0.24
Nodes (6): chat_answer(), chat_request(), exchange(), serve(), build(), build()

### Community 15 - "__init__.py"
Cohesion: 0.12
Nodes (12): check_team_methods(), latest_methods(), candidate(), method_updates(), prepare_team(), identity(), topics(), resolve_run() (+4 more)

### Community 16 - "text"
Cohesion: 0.21
Nodes (18): proposal(), plan(), review_result(), text(), calculation(), number(), calculations(), directive() (+10 more)

### Community 17 - "workspace.py"
Cohesion: 0.06
Nodes (50): Как вести задачу, Как разобрать карточку из системы управления проектами, Как собрать команду, Когда подключать управление проектом, Модуль управления, publish(), analyse(), Basis (+42 more)

### Community 18 - "commands"
Cohesion: 0.19
Nodes (14): commands(), commands(), commands(), commands(), commands(), commands(), commands(), result_options() (+6 more)

### Community 20 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 21 - "effectiveness.py"
Cohesion: 0.19
Nodes (14): check_plan(), collect(), criteria(), evidence(), expenses(), feedback(), observations(), record() (+6 more)

### Community 22 - "tomllib"
Cohesion: 0.21
Nodes (6): read(), text(), main(), packages(), render(), add_catalog()

### Community 23 - "method_sources.py"
Cohesion: 0.13
Nodes (12): main(), fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+4 more)

### Community 24 - "Как собрать документы проекта"
Cohesion: 0.08
Nodes (18): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Передача в работу, Порядок работы, Что передаёт автор, Как выбрать кадровую методику (+10 more)

### Community 28 - "TestQualification"
Cohesion: 0.44
Nodes (3): TestQualification, put(), renew()

### Community 29 - "TestWorkspace"
Cohesion: 0.18
Nodes (5): reviewed(), run(), TestBudget, TestWorkspace, send()

### Community 30 - "practice.py"
Cohesion: 0.25
Nodes (12): propose(), catalog(), check(), exact(), grant(), link(), run(), summary() (+4 more)

### Community 31 - "plan.py"
Cohesion: 0.12
Nodes (34): check_conditions(), current_files(), day(), gate(), guard(), open_claim(), participant(), require_refs() (+26 more)

### Community 32 - "method"
Cohesion: 0.05
Nodes (69): describe(), method(), audit, coordination, engineering, execution, fact_checking, Проверка причинного вывода (+61 more)

### Community 33 - "proof"
Cohesion: 0.30
Nodes (11): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+3 more)

### Community 34 - "fact_checks.py"
Cohesion: 0.17
Nodes (15): active(), attachments(), changed_files(), citation(), evidence(), inline(), replace(), local_digest() (+7 more)

### Community 35 - "portfolio.py"
Cohesion: 0.13
Nodes (16): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Расчёты и поручения, Сборка, Управление проектом, Что спрашивать у заказчика (+8 more)

### Community 37 - "profiles"
Cohesion: 0.06
Nodes (31): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+23 more)

### Community 40 - "editions.py"
Cohesion: 0.17
Nodes (11): Согласование, Как согласовать главу, apply(), check(), encode(), fields(), render(), resolve() (+3 more)

### Community 42 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 44 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 46 - "teams.py"
Cohesion: 0.11
Nodes (18): listing(), manifest(), run(), source(), install(), module_payload(), payload(), archive() (+10 more)

### Community 48 - "context"
Cohesion: 0.12
Nodes (22): api(), Протокол адаптера, Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), До переименования (+14 more)

### Community 49 - "runtime.py"
Cohesion: 0.11
Nodes (31): handle(), Как добавить методологию, Как получить инструкцию, credential_state(), discover(), environment(), get_key(), local_models() (+23 more)

### Community 52 - "extensions.md"
Cohesion: 0.17
Nodes (9): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина (+1 more)

### Community 53 - "fact-checking.md"
Cohesion: 0.16
Nodes (10): Как JEBIGA проверяет факты, Как работает команда, Как читать список источников, Справочник методик, Что вы получите, Интервью, Источники методик JEBIGA, Кадровая служба (+2 more)

### Community 54 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 55 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 57 - "README.md"
Cohesion: 0.20
Nodes (11): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата (+3 more)

### Community 58 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 59 - "Кадровая служба команды"
Cohesion: 0.11
Nodes (18): 1. Зафиксировать выбор до испытания, 2. Записать первую приёмку, 3. Проверить отчёт, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Изменение полномочий, Кадровая служба команды (+10 more)

### Community 60 - "ADR-0023. Оценка решений кадровой службы"
Cohesion: 0.50
Nodes (4): ADR-0023. Оценка решений кадровой службы, Последствия, Причина, Решение

### Community 61 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 62 - "new_task"
Cohesion: 0.18
Nodes (25): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), include_extensions(), index() (+17 more)

### Community 63 - "hashlib"
Cohesion: 0.24
Nodes (11): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик, encode(), method(), method_context(), method_file() (+3 more)

### Community 64 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 65 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 68 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 69 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 70 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 71 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 72 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 73 - "Методики кадровой службы"
Cohesion: 0.25
Nodes (8): Если в команде появятся люди, Если рекомендации расходятся, Как проверить качество подбора, Как служба использует источники, Какие решения принимает служба, Методики кадровой службы, Что меняет решение службы, Что служба вправе делать

### Community 74 - "decision"
Cohesion: 0.10
Nodes (21): 1. Соберите команду, 2. Зарегистрируйте утверждение, 3. Оформите допуски, 4. Передайте результаты исследования, 5. Получите независимую рецензию, 6. Свяжите вывод с решением, Как проверить утверждение, 1. Опишите задание (+13 more)

### Community 75 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 76 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 77 - "ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений"
Cohesion: 0.29
Nodes (7): ADR-0025. Проверка фактов, управление доказательствами и достоверностью решений, Где проходит граница автоматизации, Кто принимает решение, Последствия и ограничения, Причина, Решение, Что считается доказательством

### Community 78 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 79 - "Как команда управляет проектом"
Cohesion: 0.29
Nodes (7): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как менеджер разбирает карточку, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 80 - "Как JEBIGA подбирает команду"
Cohesion: 0.29
Nodes (7): Два примера, Как JEBIGA подбирает команду, Маркетинг. Можно ли перенести вывод на другие города, На что опираются процедуры, Финансы. Когда выгодно печатать на месте, Что видит заказчик, Что можно подключить

### Community 81 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 82 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 83 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 84 - "Справочник подключений JEBIGA"
Cohesion: 0.33
Nodes (6): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA

### Community 85 - "Память проекта, зависимости и сообщения"
Cohesion: 0.33
Nodes (6): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Служебные уведомления, Что изменит новое решение

### Community 86 - "Журнал изменений JEBIGA"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, Журнал изменений JEBIGA

### Community 87 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 88 - "agent_brief"
Cohesion: 0.24
Nodes (20): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+12 more)

### Community 89 - "snapshot"
Cohesion: 0.25
Nodes (16): load(), install(), prepare(), run(), before_brief(), before_result(), dispatch(), prepare_run() (+8 more)

### Community 90 - "read_profile"
Cohesion: 0.11
Nodes (20): profile_catalog(), read_profile(), references(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт. (+12 more)

### Community 91 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 93 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 94 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 95 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 96 - "ADR-0021. Подбор сотрудников для связанных работ"
Cohesion: 0.40
Nodes (5): ADR-0021. Подбор сотрудников для связанных работ, Границы, Причина, Проверка, Решение

### Community 97 - "digest"
Cohesion: 0.19
Nodes (7): Directory, bind(), digest(), read_definition(), confirm(), Preview, strings()

### Community 98 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 99 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 100 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 101 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 102 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 103 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 104 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 105 - "test_knowledge.py"
Cohesion: 0.19
Nodes (6): page(), seed(), TestChanges, fetch(), fetch(), fetch()

### Community 106 - "test_facts.py"
Cohesion: 0.28
Nodes (7): admit(), claim(), fact(), finding(), review(), TestFactLibrary, TestFacts

### Community 107 - "counts"
Cohesion: 0.22
Nodes (3): counts(), parse(), parse()

### Community 108 - "Как команда обновляет методики"
Cohesion: 0.25
Nodes (8): Как включить сверку, Как команда обновляет методики, Как поручить разбор специалистам, Как проверить изменение вручную, Как проверить несколько проектов, Как проверить сотрудников, Что поручить в чате, affected()

### Community 109 - "selection.py"
Cohesion: 0.22
Nodes (3): alternative(), combinations(), search()

### Community 110 - "Как создать и подключить свой адаптер"
Cohesion: 0.25
Nodes (8): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание, Установка

### Community 111 - "team_catalog"
Cohesion: 0.36
Nodes (7): git(), team_catalog(), local(), read(), register(), from_folder(), Как пополнить каталог

### Community 115 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 117 - "unavailable"
Cohesion: 0.40
Nodes (3): Как выбрать методику, Проверка источников методик, unavailable()

### Community 118 - "check"
Cohesion: 0.40
Nodes (5): check(), focus_keys(), known(), recommend(), words()

### Community 119 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 120 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 121 - "ADR-0020. Уведомления об изменении методик и оценка влияния на проекты"
Cohesion: 0.40
Nodes (5): ADR-0020. Уведомления об изменении методик и оценка влияния на проекты, Границы проектов, Отказы и восстановление, Причина, Проверка границ

### Community 123 - "ADR-0024. Полномочия и приёмка работ"
Cohesion: 0.50
Nodes (4): ADR-0024. Полномочия и приёмка работ, Последствия, Причина, Решение

## Knowledge Gaps
- **48 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+43 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 560 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `brief()` connect `knowledge.py` to `portfolio.py`, `question`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`, `editions.py`, `decision`, `context`, `workspace.py`, `extensions.md`, `Память проекта, зависимости и сообщения`, `Работа с JEBIGA`, `Разработка JEBIGA`, `Кадровая служба команды`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Перед каждым содержательным вопросом`) actually correct?**
  _`checked()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _48 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.12698412698412698 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `adapter_catalog.py`, `question`, `relative`, `publications.py`, `manage_staff`, `knowledge.py`, `governance.py`, `text`, `workspace.py`, `plan.py`, `proof`, `portfolio.py`, `editions.py`, `teams.py`, `runtime.py`, `new_task`, `agent_brief`, `snapshot`, `digest`, `team_catalog`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Should `question` be split into smaller, more focused modules?**
  _Cohesion score 0.0781981981981982 - nodes in this community are weakly interconnected._
- **Why does `context()` connect `context` to `proof`, `portfolio.py`, `publications.py`, `decision`, `governance.py`, `Как команда обновляет методики`, `knowledge.py`, `Как создать и подключить свой адаптер`, `__init__.py`, `workspace.py`, `Память проекта, зависимости и сообщения`, `snapshot`, `Кадровая служба команды`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._