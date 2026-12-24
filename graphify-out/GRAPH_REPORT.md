# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1670 nodes · 4889 edges · 100 communities (80 shown, 20 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 282 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- governance.py
- jebiga.py
- __init__.py
- TestReleases
- interview.py
- json
- question
- publications.py
- runtime.py
- teams.py
- knowledge.py
- _api.py
- proof
- method_sources.py
- monitor.py
- workspace.py
- TestJEBIGA
- TestRuntime
- build_release.py
- EmployeeTests
- ManagementTests
- TestWorkspace
- commands
- TestService
- TestBudget
- TestQualification
- text
- AdapterTests
- TestPublications
- revise
- re
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- README.md
- TestAuditRules
- Roster
- plan.py
- usage.md
- context
- brief
- Работа с JEBIGA
- amend
- Как подключить свой модуль правил
- editions.py
- digest
- Как работает JEBIGA
- fact_checks.py
- Как создать и подключить свой адаптер
- runtime.md
- connections.py
- manage_staff
- Методологии
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- techniques.py
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Как проверить универсальность решения JEBIGA
- Управление проектом
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- JEBIGA-NNN
- Как подключить модель сотруднику
- method
- profiles
- До переименования
- ADR-0001. Независимость JEBIGA Core от состава команды
- checked
- agent_brief
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- ADR-0019. Обновление методик и повторная проверка сотрудников
- Как принять результат
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Учебный пример. Как сократить очередь на выставку
- Как испытать независимого аудитора
- read_profile
- os
- team_catalog
- Бюджет проекта
- language_prompt.py
- Team
- ollama.py
- TransportTests
- InvalidLanguageCode

## God Nodes (most connected - your core abstractions)
1. `checked()` - 93 edges
2. `text()` - 60 edges
3. `TestReleases` - 51 edges
4. `digest()` - 45 edges
5. `profiles()` - 41 edges
6. `check_path()` - 37 edges
7. `agent_brief()` - 36 edges
8. `main()` - 36 edges
9. `run()` - 33 edges
10. `proof()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как проверить результат до записи` --references--> `before_result()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/__init__.py
- `Как проверить выбор в JEBIGA` --references--> `facts()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/verification.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/editions.py -> .agents/skills/jebiga/scripts/policy/monitor.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 5-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/knowledge.py -> .agents/skills/jebiga/scripts/policy/compose.py -> .agents/skills/jebiga/scripts/policy/governance.py -> .agents/skills/jebiga/scripts/policy/audit.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (100 total, 20 thin omitted)

### Community 0 - "governance.py"
Cohesion: 0.14
Nodes (28): admission(), binding(), doc_task_keys(), order(), portfolio(), positions(), positive(), prepare() (+20 more)

### Community 1 - "jebiga.py"
Cohesion: 0.17
Nodes (27): catalog(), check_conflicts(), current_catalog(), describe(), extend_task(), extension_catalog(), include_extensions(), install_pack() (+19 more)

### Community 2 - "__init__.py"
Cohesion: 0.14
Nodes (17): before_brief(), before_result(), check_team_methods(), prepare_run(), prepare_team(), qualify(), registry(), identity() (+9 more)

### Community 3 - "TestReleases"
Cohesion: 0.09
Nodes (6): TestAudit, TestComposition, next_version(), TestReleases, commands(), verify()

### Community 4 - "interview.py"
Cohesion: 0.19
Nodes (18): assess(), diagram(), document_matches(), encode(), expert_admission(), main(), method(), method_context() (+10 more)

### Community 5 - "json"
Cohesion: 0.16
Nodes (5): handle(), handle(), settings(), method_report(), reviewed()

### Community 6 - "question"
Cohesion: 0.06
Nodes (46): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, 1. Определите, что проверить, 2. Запросите подбор (+38 more)

### Community 7 - "publications.py"
Cohesion: 0.13
Nodes (20): amount(), display(), Ledger, quantities(), manage_budget(), block_html(), budget_html(), cards() (+12 more)

### Community 8 - "runtime.py"
Cohesion: 0.16
Nodes (20): Как добавить методологию, Как получить инструкцию, commands(), blocked(), commands(), describe(), discover(), dispatch() (+12 more)

### Community 9 - "teams.py"
Cohesion: 0.10
Nodes (25): validate(), build(), assign(), include(), commands(), listing(), manifest(), run() (+17 more)

### Community 10 - "knowledge.py"
Cohesion: 0.24
Nodes (18): accept(), exam(), examine(), pending(), process(), run(), run_trial(), service() (+10 more)

### Community 11 - "_api.py"
Cohesion: 0.05
Nodes (24): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+16 more)

### Community 12 - "proof"
Cohesion: 0.18
Nodes (4): proof(), Registry, Requirements, visit()

### Community 13 - "method_sources.py"
Cohesion: 0.12
Nodes (11): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+3 more)

### Community 14 - "monitor.py"
Cohesion: 0.10
Nodes (13): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Передача в работу, Порядок работы, Что передаёт автор, changes() (+5 more)

### Community 15 - "workspace.py"
Cohesion: 0.08
Nodes (40): Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA, publish(), project() (+32 more)

### Community 17 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 18 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 22 - "commands"
Cohesion: 0.27
Nodes (10): commands(), commands(), commands(), commands(), result_options(), commands(), commands(), commands() (+2 more)

### Community 23 - "TestService"
Cohesion: 0.21
Nodes (6): page(), proposal(), seed(), TestChanges, fetch(), TestService

### Community 26 - "text"
Cohesion: 0.14
Nodes (19): Подготовьте смету, forecast(), check(), propose(), commands(), bind(), catalog(), check() (+11 more)

### Community 29 - "revise"
Cohesion: 0.14
Nodes (13): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик, Согласование, Как команда обновляет методики, Как поручить разбор специалистам (+5 more)

### Community 30 - "re"
Cohesion: 0.16
Nodes (17): Расчёты и поручения, preview(), review_result(), calculation(), calculations(), confirm(), directive(), document() (+9 more)

### Community 31 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 34 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 36 - "README.md"
Cohesion: 0.09
Nodes (20): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите, Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами (+12 more)

### Community 39 - "Roster"
Cohesion: 0.15
Nodes (5): commands(), now(), permission(), Roster, same_method()

### Community 41 - "plan.py"
Cohesion: 0.21
Nodes (18): experiment(), assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+10 more)

### Community 43 - "context"
Cohesion: 0.11
Nodes (22): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления (+14 more)

### Community 44 - "brief"
Cohesion: 0.11
Nodes (20): Если основной чат работает в Claude или Codex, Как выполнить задание, Как сотрудник получает модель, Когда подключать модель к JEBIGA, Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение (+12 more)

### Community 45 - "Работа с JEBIGA"
Cohesion: 0.10
Nodes (20): Агенты Codex, Выбор установки, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как команда проверяет факты, Как контролировать бюджет, Как начать и продолжить задачу (+12 more)

### Community 46 - "amend"
Cohesion: 0.25
Nodes (15): Как проверить сотрудников, required(), classify(), field(), add_areas(), affected(), amend(), apply() (+7 more)

### Community 47 - "Как подключить свой модуль правил"
Cohesion: 0.20
Nodes (10): Интерфейс 1, Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи, Как связать решение с памятью, Проверка в отдельном проекте (+2 more)

### Community 48 - "editions.py"
Cohesion: 0.17
Nodes (14): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Что изменит новое решение, append(), apply(), encode() (+6 more)

### Community 49 - "digest"
Cohesion: 0.24
Nodes (12): check_report(), current(), decide(), finish(), gate(), materials(), prepare(), reviews() (+4 more)

### Community 50 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 51 - "fact_checks.py"
Cohesion: 0.15
Nodes (17): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, attachments(), changed_files(), citation() (+9 more)

### Community 52 - "Как создать и подключить свой адаптер"
Cohesion: 0.22
Nodes (9): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+1 more)

### Community 53 - "runtime.md"
Cohesion: 0.25
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

### Community 54 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 55 - "manage_staff"
Cohesion: 0.35
Nodes (8): api(), Directory, dispatch(), latest_methods(), manage_staff(), candidate(), method_updates(), show_staff()

### Community 56 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 57 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 58 - "techniques.py"
Cohesion: 0.22
Nodes (11): catalog(), check(), focus_keys(), known(), read(), recommend(), text(), words() (+3 more)

### Community 59 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 60 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 61 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 62 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 63 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 64 - "Управление проектом"
Cohesion: 0.33
Nodes (6): Выбор подхода, Если основание изменилось, Исполнение, Проверка улучшений, Сборка, Управление проектом

### Community 65 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 66 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 67 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 68 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 69 - "Как подключить модель сотруднику"
Cohesion: 0.33
Nodes (6): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok

### Community 70 - "method"
Cohesion: 0.10
Nodes (35): describe(), method(), audit, coordination, engineering, execution, leadership, management_methods (+27 more)

### Community 71 - "profiles"
Cohesion: 0.07
Nodes (27): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+19 more)

### Community 72 - "До переименования"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, До переименования, Журнал изменений JEBIGA

### Community 73 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 74 - "checked"
Cohesion: 0.20
Nodes (23): active_methods(), add_roles(), assign(), assignment_lock(), execute(), language_tag(), legacy_context(), load_policy() (+15 more)

### Community 75 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+13 more)

### Community 76 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 77 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 78 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 79 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 80 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 81 - "ADR-0019. Обновление методик и повторная проверка сотрудников"
Cohesion: 0.40
Nodes (5): ADR-0019. Обновление методик и повторная проверка сотрудников, Границы применения, Последствия, Причина, Решение

### Community 82 - "Как принять результат"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 83 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 84 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 85 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 86 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 87 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 88 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 89 - "Учебный пример. Как сократить очередь на выставку"
Cohesion: 0.50
Nodes (4): Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 90 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 91 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 92 - "os"
Cohesion: 0.29
Nodes (3): add_catalog(), build(), snapshot()

### Community 93 - "team_catalog"
Cohesion: 0.31
Nodes (8): git(), index(), team_catalog(), local(), read(), register(), from_folder(), Как пополнить каталог

### Community 94 - "Бюджет проекта"
Cohesion: 0.29
Nodes (7): Бюджет проекта, Действия при дефиците, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 475 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `governance.py`, `jebiga.py`, `__init__.py`, `question`, `publications.py`, `runtime.py`, `teams.py`, `knowledge.py`, `proof`, `monitor.py`, `workspace.py`, `text`, `re`, `Roster`, `plan.py`, `editions.py`, `digest`, `connections.py`, `agent_brief`, `team_catalog`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `governance.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14114114114114115 - nodes in this community are weakly interconnected._
- **Why does `brief()` connect `brief` to `Управление проектом`, `question`, `До переименования`, `knowledge.py`, `context`, `_api.py`, `monitor.py`, `Как подключить свой модуль правил`, `editions.py`, `revise`, `ADR-0006. Независимость JEBIGA от модели и среды исполнения`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Should `__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14333333333333334 - nodes in this community are weakly interconnected._
- **Why does `context()` connect `context` to `Управление проектом`, `governance.py`, `__init__.py`, `publications.py`, `До переименования`, `knowledge.py`, `_api.py`, `brief`, `workspace.py`, `editions.py`, `digest`, `Как создать и подключить свой адаптер`, `manage_staff`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._