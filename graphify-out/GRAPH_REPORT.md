# Graph Report - JEBIGA  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1479 nodes · 4180 edges · 89 communities (75 shown, 14 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 200 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- governance.py
- method_sources.py
- jebiga.py
- TestReleases
- question
- teams.py
- json
- _api.py
- proof
- checked
- context
- __init__.py
- runtime.py
- profiles
- TestJEBIGA
- TestRuntime
- publications.py
- EmployeeTests
- Методологии
- workspace.py
- TestWorkspace
- TestBudget
- re
- TestQualification
- ManagementTests
- AdapterTests
- TestPublications
- method
- ProviderTests
- interface
- TestBuildRelease
- build_release.py
- Как создать и подключить свой адаптер
- agent_brief
- usage.md
- Работа с JEBIGA
- Сотрудники проекта и назначения в команду
- text
- interview.py
- amend
- README.md
- audit.py
- Как работает JEBIGA
- fact_checks.py
- project
- Независимая проверка расчётов
- techniques.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как собрать документы проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- analyst-guide.md
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- Разработка JEBIGA
- Как подключить свой модуль правил
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- ADR-0005. Границы Core, общая память и обмен данными
- Методики интервью и проверка работы аналитика
- JEBIGA-NNN
- qualification.py
- JEBIGA
- ADR-0001. Независимость JEBIGA Core от состава команды
- Team
- До переименования
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- Модуль управления
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0011. Сборка команды под задачу
- ADR-0012. Уровни управления и полномочия
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- plan/README.md
- template
- read_profile
- team_catalog
- Управление проектом
- describe
- Как команда управляет проектом
- Независимый аудит проекта
- language_prompt.py
- ADR-0007. Выбор подключения и доступ к ключам API
- InvalidLanguageCode

## God Nodes (most connected - your core abstractions)
1. `checked()` - 82 edges
2. `TestReleases` - 50 edges
3. `text()` - 49 edges
4. `profiles()` - 39 edges
5. `check_path()` - 37 edges
6. `agent_brief()` - 36 edges
7. `main()` - 36 edges
8. `run()` - 29 edges
9. `digest()` - 29 edges
10. `proof()` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Как управлять несколькими проектами` --references--> `portfolio()`  [INFERRED]
  docs/management-guide.md → .agents/skills/jebiga/scripts/policy/execution.py
- `Как проверить результат до записи` --references--> `before_result()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/policy/__init__.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Как подключить независимый аудит` --references--> `profile()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/runtime.py
- `Как потребовать согласование перед выдачей задания` --references--> `database()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (89 total, 14 thin omitted)

### Community 0 - "governance.py"
Cohesion: 0.22
Nodes (21): gate(), admission(), binding(), portfolio(), positions(), schedule(), transition(), active() (+13 more)

### Community 1 - "method_sources.py"
Cohesion: 0.11
Nodes (7): Document, fetch(), fingerprint(), NoRedirect, check(), trial(), verify()

### Community 2 - "jebiga.py"
Cohesion: 0.18
Nodes (23): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), install_pack(), install_team() (+15 more)

### Community 3 - "TestReleases"
Cohesion: 0.09
Nodes (6): TestAudit, TestComposition, next_version(), TestReleases, commands(), verify()

### Community 4 - "question"
Cohesion: 0.07
Nodes (40): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью (+32 more)

### Community 5 - "teams.py"
Cohesion: 0.29
Nodes (9): validate(), validate(), validate_team(), field(), from_archive(), read(), load(), manifest() (+1 more)

### Community 6 - "json"
Cohesion: 0.05
Nodes (23): handle(), api(), handle(), save(), invoke(), handle(), settings(), install() (+15 more)

### Community 7 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 8 - "proof"
Cohesion: 0.19
Nodes (4): proof(), Registry, failures(), Requirements

### Community 9 - "checked"
Cohesion: 0.19
Nodes (25): active_methods(), add_roles(), assign(), assignment_lock(), execute(), extend_task(), language_tag(), legacy_context() (+17 more)

### Community 10 - "context"
Cohesion: 0.13
Nodes (19): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, context(), JEBIGA Core 0.18.0, Выпуски ролей, Модуль управления (+11 more)

### Community 11 - "__init__.py"
Cohesion: 0.06
Nodes (39): commands(), load(), commands(), commands(), Directory, commands(), before_brief(), before_result() (+31 more)

### Community 12 - "runtime.py"
Cohesion: 0.07
Nodes (50): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя, Как выполнить задание, Как подключить Ollama или Codex CLI (+42 more)

### Community 13 - "profiles"
Cohesion: 0.07
Nodes (27): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_database (+19 more)

### Community 15 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 16 - "publications.py"
Cohesion: 0.11
Nodes (25): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+17 more)

### Community 18 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 19 - "workspace.py"
Cohesion: 0.27
Nodes (15): analyse(), commands(), database(), delivery(), entry(), graph(), identifier(), latest() (+7 more)

### Community 22 - "re"
Cohesion: 0.20
Nodes (11): review_result(), calculation(), calculations(), confirm(), directive(), document(), equations(), facts() (+3 more)

### Community 27 - "method"
Cohesion: 0.15
Nodes (24): method(), leadership, management_methods, Agile, Hybrid, Kaizen, Kanban, Lean (+16 more)

### Community 29 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 31 - "build_release.py"
Cohesion: 0.26
Nodes (11): archive(), build(), build_adapter(), build_agent(), build_catalog(), build_components(), build_core(), build_module() (+3 more)

### Community 32 - "Как создать и подключить свой адаптер"
Cohesion: 0.22
Nodes (10): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Протокол адаптера, Создание (+2 more)

### Community 33 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping, five_whys (+13 more)

### Community 34 - "usage.md"
Cohesion: 0.38
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 35 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 37 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 38 - "text"
Cohesion: 0.24
Nodes (20): experiment(), assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+12 more)

### Community 39 - "interview.py"
Cohesion: 0.19
Nodes (16): assess(), diagram(), document_matches(), encode(), expert_admission(), main(), method(), method_file() (+8 more)

### Community 40 - "amend"
Cohesion: 0.24
Nodes (16): required(), classify(), evidence(), field(), source(), add_areas(), affected(), amend() (+8 more)

### Community 41 - "README.md"
Cohesion: 0.11
Nodes (18): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, Если основной чат работает в Claude или Codex, Как выполнить задание (+10 more)

### Community 42 - "audit.py"
Cohesion: 0.20
Nodes (12): check_report(), current(), decide(), finish(), materials(), prepare(), reviews(), run() (+4 more)

### Community 43 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 44 - "fact_checks.py"
Cohesion: 0.25
Nodes (10): attachments(), changed_files(), citation(), inline(), replace(), local_digest(), plain(), render() (+2 more)

### Community 45 - "project"
Cohesion: 0.22
Nodes (8): Установка, Две области памяти, Как передать результат, Память проекта, зависимости и сообщения, Что изменит новое решение, project(), publish(), run()

### Community 46 - "Независимая проверка расчётов"
Cohesion: 0.40
Nodes (5): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов

### Community 47 - "techniques.py"
Cohesion: 0.24
Nodes (12): main(), refresh(), report(), run(), catalog(), check(), focus_keys(), known() (+4 more)

### Community 48 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 49 - "Как собрать документы проекта"
Cohesion: 0.25
Nodes (8): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор

### Community 50 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 51 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 52 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 53 - "analyst-guide.md"
Cohesion: 0.29
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 54 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 55 - "Разработка JEBIGA"
Cohesion: 0.25
Nodes (8): Испытания аналитика, Как добавить команду, Как добавить экспертизу, Локальные хуки Git, Проверка автора коммитов, Проверка универсальности, Разработка JEBIGA, Сборка выпусков

### Community 56 - "Как подключить свой модуль правил"
Cohesion: 0.25
Nodes (8): Как подключить документы, Как подключить независимый аудит, Как подключить свой модуль правил, Как потребовать согласование перед выдачей задания, Как проверить результат до записи, Проверка в отдельном проекте, Управление исполнением, Формат архива

### Community 57 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 58 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 59 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 60 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 61 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 62 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 63 - "qualification.py"
Cohesion: 0.15
Nodes (7): commands(), doc_task_keys(), order(), positive(), prepare(), digest(), read_log()

### Community 64 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 65 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 67 - "До переименования"
Cohesion: 0.40
Nodes (5): 2026-12-21, 2026-12-22, 2026-12-23, До переименования, Журнал изменений JEBIGA

### Community 68 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 69 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 70 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 71 - "Модуль управления"
Cohesion: 0.50
Nodes (4): Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления

### Community 72 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 73 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 74 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 75 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 76 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 77 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 78 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 79 - "template"
Cohesion: 0.13
Nodes (11): build(), assign(), include(), listing(), manifest(), run(), source(), read() (+3 more)

### Community 80 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 81 - "team_catalog"
Cohesion: 0.29
Nodes (9): git(), index(), revision(), team_catalog(), local(), read(), register(), from_folder() (+1 more)

### Community 82 - "Управление проектом"
Cohesion: 0.25
Nodes (8): Выбор подхода, Исполнение, Как добавить методологию, Проверка улучшений, Расчёты и поручения, Сборка, Согласование, Управление проектом

### Community 83 - "describe"
Cohesion: 0.39
Nodes (8): describe(), audit, coordination, engineering, execution, planning, qualification, jebiga_project_auditor

### Community 84 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 85 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 87 - "ADR-0007. Выбор подключения и доступ к ключам API"
Cohesion: 0.40
Nodes (5): ADR-0007. Выбор подключения и доступ к ключам API, Адаптеры проекта, Последствия, Причина, Решение

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 445 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `context()` connect `context` to `Как создать и подключить свой адаптер`, `governance.py`, `JEBIGA`, `До переименования`, `Модуль управления`, `audit.py`, `__init__.py`, `project`, `publications.py`, `Управление проектом`, `Кадровая служба команды`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `method_sources.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11428571428571428 - nodes in this community are weakly interconnected._
- **Why does `checked()` connect `checked` to `governance.py`, `agent_brief`, `jebiga.py`, `question`, `teams.py`, `text`, `json`, `proof`, `audit.py`, `__init__.py`, `runtime.py`, `template`, `publications.py`, `team_catalog`, `Управление проектом`, `workspace.py`, `re`, `qualification.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.09325396825396826 - nodes in this community are weakly interconnected._
- **Why does `profiles()` connect `profiles` to `agent_brief`, `jebiga.py`, `checked`, `describe`, `method`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._