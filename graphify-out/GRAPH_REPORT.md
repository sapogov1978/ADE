# Graph Report - JEBIGA  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1572 nodes · 4495 edges · 95 communities (80 shown, 15 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 216 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- method_sources.py
- jebiga.py
- TestReleases
- question
- publications.py
- sys
- teams.py
- __init__.py
- governance.py
- _api.py
- proof
- profiles
- build_release.py
- text
- connections.py
- json
- plan.py
- TestJEBIGA
- TestRuntime
- runtime.py
- workspace.py
- EmployeeTests
- ManagementTests
- TestWorkspace
- TestBudget
- TestQualification
- audit.py
- qualification.py
- AdapterTests
- TestPublications
- commands
- Управление проектом
- interview_benchmark.py
- ProviderTests
- interface
- TestBuildRelease
- Работа с JEBIGA
- Как создать и подключить свой адаптер
- TransportTests
- README.md
- extensions.md
- interview.py
- context
- amend
- ADR-0011. Сборка команды под задачу
- fact_checks.py
- checked
- Как работает JEBIGA
- Методологии
- techniques.py
- ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта
- Как собрать документы проекта
- Кадровая служба команды
- ADR-0002. Управление составом команды и жизненным циклом компетенций
- ADR-0003. Модель компетенций и квалификационных требований
- Сотрудники проекта и назначения в команду
- ADR-0006. Независимость JEBIGA от модели и среды исполнения
- agent_brief
- Как проверить универсальность решения JEBIGA
- Работа с репозиторием JEBIGA
- Как собрать команду под задачу
- Методики интервью и проверка работы аналитика
- JEBIGA-NNN
- Как проверить квалификацию исполнителя
- JEBIGA
- Журнал изменений JEBIGA
- read_profile
- ADR-0001. Независимость JEBIGA Core от состава команды
- ADR-0005. Границы Core, общая память и обмен данными
- Как команда управляет проектом
- main
- project
- ADR-0009. Независимый аудит проекта и решение заказчика
- ADR-0010. Общий документ проекта и документы по запросу
- ADR-0016. Проверка оснований, расчётов и полномочий
- ADR-0017. Актуальность решений и границы вопросов заказчику
- ADR-0018. Пакеты методик и проверка результатов
- team_catalog
- Пакеты методик
- ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию
- ADR-0012. Уровни управления и полномочия
- plan/README.md
- Как испытать независимого аудитора
- ollama.py
- Независимый аудит проекта
- Память проекта, зависимости и сообщения
- language_prompt.py
- ADR-0013. Подключаемые методологии управления
- ADR-0014. Управление исполнением и отклонениями
- ADR-0015. Оценка эффективности и улучшение работы
- Как проходит интервью
- Источники методик JEBIGA

## God Nodes (most connected - your core abstractions)
1. `checked()` - 83 edges
2. `text()` - 56 edges
3. `TestReleases` - 50 edges
4. `profiles()` - 39 edges
5. `check_path()` - 37 edges
6. `agent_brief()` - 36 edges
7. `main()` - 36 edges
8. `digest()` - 34 edges
9. `run()` - 33 edges
10. `proof()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `Как связать решение с памятью` --references--> `StaleBasis`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/workspace.py
- `3. Получите заключение` --references--> `revision()`  [INFERRED]
  components/interview/methods/interview/domains.md → .agents/skills/jebiga/scripts/jebiga.py
- `Что получает проект` --references--> `revision()`  [INFERRED]
  docs/usage.md → .agents/skills/jebiga/scripts/jebiga.py
- `Как выбрать области проверки` --references--> `profile()`  [INFERRED]
  components/interview/methods/interview/interview.md → .agents/skills/jebiga/scripts/runtime.py
- `Как подключить независимый аудит` --references--> `profile()`  [INFERRED]
  docs/policy-module.md → .agents/skills/jebiga/scripts/runtime.py

## Import Cycles
- 3-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`
- 4-file cycle: `.agents/skills/jebiga/scripts/policy/__init__.py -> .agents/skills/jebiga/scripts/policy/plan.py -> .agents/skills/jebiga/scripts/policy/publications.py -> .agents/skills/jebiga/scripts/policy/budget.py -> .agents/skills/jebiga/scripts/policy/__init__.py`

## Communities (95 total, 15 thin omitted)

### Community 0 - "method_sources.py"
Cohesion: 0.09
Nodes (17): Document, fetch(), fingerprint(), main(), NoRedirect, refresh(), report(), run() (+9 more)

### Community 1 - "jebiga.py"
Cohesion: 0.19
Nodes (20): catalog(), check_conflicts(), current_catalog(), describe(), extension_catalog(), include_extensions(), index(), install_pack() (+12 more)

### Community 2 - "TestReleases"
Cohesion: 0.09
Nodes (6): TestAudit, TestComposition, next_version(), TestReleases, commands(), verify()

### Community 3 - "question"
Cohesion: 0.07
Nodes (39): 1. Определите, что проверить, 2. Запросите подбор, 3. Получите заключение, 4. Повторите проверку, Проверка полноты интервью по предметным областям, Выделите время и назначьте проверку, Подготовьте документ, Проверка фактов и повторное интервью (+31 more)

### Community 4 - "publications.py"
Cohesion: 0.09
Nodes (29): Бюджет проекта, Действия при дефиците, Подготовьте смету, Примеры смет, Проведите испытание, Сравните кандидатов и откройте резерв, Установите лимиты, Учтите фактические расходы (+21 more)

### Community 5 - "sys"
Cohesion: 0.12
Nodes (3): add_catalog(), build(), snapshot()

### Community 6 - "teams.py"
Cohesion: 0.05
Nodes (56): validate(), build(), assign(), include(), commands(), describe(), listing(), manifest() (+48 more)

### Community 7 - "__init__.py"
Cohesion: 0.06
Nodes (38): load(), Directory, before_brief(), before_result(), check_team_methods(), dispatch(), latest_methods(), manage_staff() (+30 more)

### Community 8 - "governance.py"
Cohesion: 0.15
Nodes (28): gate(), admission(), binding(), doc_task_keys(), experiment(), order(), portfolio(), positions() (+20 more)

### Community 9 - "_api.py"
Cohesion: 0.11
Nodes (10): chat_answer(), chat_request(), counts(), exchange(), serve(), parse(), build(), parse() (+2 more)

### Community 10 - "proof"
Cohesion: 0.18
Nodes (5): proof(), Registry, failures(), Requirements, visit()

### Community 11 - "profiles"
Cohesion: 0.07
Nodes (28): profiles(), jebiga_design_reviewer, jebiga_game_designer, jebiga_system_architect, jebiga_technologist, jebiga_ui_designer, jebiga_ux_designer, jebiga_backend (+20 more)

### Community 12 - "build_release.py"
Cohesion: 0.18
Nodes (14): install(), module_payload(), payload(), archive(), build(), build_adapter(), build_agent(), build_catalog() (+6 more)

### Community 13 - "text"
Cohesion: 0.19
Nodes (16): review_result(), text(), calculation(), calculations(), confirm(), directive(), document(), equations() (+8 more)

### Community 14 - "connections.py"
Cohesion: 0.18
Nodes (18): discover(), entry(), load(), manage(), metadata(), path_for(), credential_state(), discover() (+10 more)

### Community 15 - "json"
Cohesion: 0.14
Nodes (6): handle(), handle(), settings(), method_report(), reviewed(), TestAuditRules

### Community 16 - "plan.py"
Cohesion: 0.20
Nodes (20): check_basis(), assemble(), chapter(), current(), encode(), fields(), graph(), ids() (+12 more)

### Community 18 - "TestRuntime"
Cohesion: 0.30
Nodes (4): TestRuntime, do_GET(), do_POST(), reply()

### Community 19 - "runtime.py"
Cohesion: 0.20
Nodes (19): commands(), blocked(), commands(), describe(), discover(), dispatch(), invoke(), manage() (+11 more)

### Community 20 - "workspace.py"
Cohesion: 0.21
Nodes (17): analyse(), Basis, commands(), database(), delivery(), entry(), graph(), identifier() (+9 more)

### Community 26 - "audit.py"
Cohesion: 0.25
Nodes (9): check_report(), current(), decide(), finish(), materials(), prepare(), reviews(), run() (+1 more)

### Community 27 - "qualification.py"
Cohesion: 0.15
Nodes (15): bind(), catalog(), check(), exact(), get(), grant(), link(), run() (+7 more)

### Community 30 - "commands"
Cohesion: 0.27
Nodes (10): commands(), commands(), commands(), commands(), commands(), result_options(), commands(), commands() (+2 more)

### Community 31 - "Управление проектом"
Cohesion: 0.06
Nodes (24): Выбор подхода, Если основание изменилось, Исполнение, Как добавить методологию, Проверка улучшений, Расчёты и поручения, Сборка, Согласование (+16 more)

### Community 32 - "interview_benchmark.py"
Cohesion: 0.29
Nodes (7): compare(), excerpt(), form(), integer(), load(), score(), suite_id()

### Community 34 - "interface"
Cohesion: 0.29
Nodes (6): interface, default_prompt, display_name, short_description, policy, allow_implicit_invocation

### Community 36 - "Работа с JEBIGA"
Cohesion: 0.08
Nodes (26): Агенты Codex, Выбор установки, Где искать готовые решения, Интервью, Интервью прежних версий, Как аналитик проверяет полноту интервью, Как добавить методику, Как команда проверяет факты (+18 more)

### Community 37 - "Как создать и подключить свой адаптер"
Cohesion: 0.29
Nodes (7): Если подключение не работает, Как создать и подключить свой адаптер, Обновление и удаление, Подключение модели, Подключение своего API, Пробное задание, Создание

### Community 41 - "README.md"
Cohesion: 0.24
Nodes (8): Как запустить, Как работает платформа, Как скачать, Модели и адаптеры, От идеи до проверяемого результата, Подробнее, Свои агенты и компетенции, Что даёт JEBIGA

### Community 42 - "extensions.md"
Cohesion: 0.12
Nodes (15): Где сохранить ключ, Как подключить модель сотруднику, Назначение и допуск, Перед началом, Тестировщик на DeepSeek, Технический писатель на Grok, Если основной чат работает в Claude или Codex, Как выполнить задание (+7 more)

### Community 44 - "interview.py"
Cohesion: 0.22
Nodes (17): assess(), document_matches(), encode(), expert_admission(), main(), method(), method_context(), method_file() (+9 more)

### Community 45 - "context"
Cohesion: 0.11
Nodes (22): Изменение состава, Правила формата, Пример команды из одного агента, Свои агенты, экспертизы и команды, Как вести задачу, Как собрать команду, Когда подключать управление проектом, Модуль управления (+14 more)

### Community 46 - "amend"
Cohesion: 0.28
Nodes (14): required(), classify(), field(), add_areas(), affected(), amend(), apply(), assess_domain() (+6 more)

### Community 47 - "ADR-0011. Сборка команды под задачу"
Cohesion: 0.50
Nodes (4): ADR-0011. Сборка команды под задачу, Причина, Проверка, Решение

### Community 48 - "fact_checks.py"
Cohesion: 0.13
Nodes (18): Где нужен протокол, Границы проверки, Зачем нужны два сотрудника, Как проверить одну операцию, Независимая проверка расчётов, attachments(), changed_files(), citation() (+10 more)

### Community 49 - "checked"
Cohesion: 0.23
Nodes (20): active_methods(), add_roles(), assign(), extend_task(), latest_version(), legacy_context(), load_policy(), local_profiles() (+12 more)

### Community 50 - "Как работает JEBIGA"
Cohesion: 0.14
Nodes (14): Architecture & Design, Cross-functional services, Engineering, Product & Business, Quality & Documentation, Как работает JEBIGA, Как развивается JEBIGA, Команда для задачи (+6 more)

### Community 51 - "Методологии"
Cohesion: 0.18
Nodes (11): Как добавить методологию, Как менеджер обосновывает выбор, Как проверить выбор в JEBIGA, Как проверить работу менеджера, Как разбить работу на этапы, Как распределить работу и избежать очередей, Как улучшить процесс и сохранить качество, Как управлять несколькими проектами (+3 more)

### Community 52 - "techniques.py"
Cohesion: 0.36
Nodes (8): catalog(), check(), focus_keys(), known(), read(), recommend(), text(), words()

### Community 53 - "ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта"
Cohesion: 0.20
Nodes (10): ADR-0004. Управление ресурсами, стоимостью и бюджетом проекта, Действия при дефиците, Как получить первую оценку, Контрольные случаи, Модель ресурсов, Ответственность, Порядок подбора и выдачи задания, Причина (+2 more)

### Community 54 - "Как собрать документы проекта"
Cohesion: 0.25
Nodes (8): Как добавить свой формат, Как задать главы, Как получить документ, Как собрать документы проекта, Как согласовать главу, Передача в работу, Порядок работы, Что передаёт автор

### Community 55 - "Кадровая служба команды"
Cohesion: 0.22
Nodes (9): Актуальность, Возврат и снятие экспертизы, Запрос на подбор, Заявка и решение, Изменение полномочий, Кадровая служба команды, Назначение сотрудника, Обучение и обновление (+1 more)

### Community 56 - "ADR-0002. Управление составом команды и жизненным циклом компетенций"
Cohesion: 0.22
Nodes (9): ADR-0002. Управление составом команды и жизненным циклом компетенций, Жизненный цикл компетенции, Как служба выбирает решение, Полномочия, Последствия и границы, Причина, Приёмка, Проверка компетенции (+1 more)

### Community 57 - "ADR-0003. Модель компетенций и квалификационных требований"
Cohesion: 0.22
Nodes (9): ADR-0003. Модель компетенций и квалификационных требований, Алгоритм подбора, Зависимости, Как получить требования из замысла, Причина, Решение, Совместимость и приёмка, Состав модели (+1 more)

### Community 58 - "Сотрудники проекта и назначения в команду"
Cohesion: 0.25
Nodes (8): 1. Найдите сотрудника, 2. Зарегистрируйте профиль, 3. Назначьте сотрудника, 4. Проверьте квалификацию для задания, 5. Выдайте работу, Изменение профиля и завершение назначения, Несколько сотрудников одной роли, Сотрудники проекта и назначения в команду

### Community 59 - "ADR-0006. Независимость JEBIGA от модели и среды исполнения"
Cohesion: 0.25
Nodes (8): ADR-0006. Независимость JEBIGA от модели и среды исполнения, Два способа выдачи, Первые адаптеры, Причина, Проверка конфигурации, Проверка решения, Результаты и границы доверия, Решение

### Community 60 - "agent_brief"
Cohesion: 0.22
Nodes (21): agent_brief(), method_for(), interview, assumption_mapping, critical_incident, decision_tables, event_storming, example_mapping (+13 more)

### Community 61 - "Как проверить универсальность решения JEBIGA"
Cohesion: 0.25
Nodes (8): Знакомая проблема, неизвестная причина, Известная задача без исследования, Как проверить оба профиля, Как проверить универсальность решения JEBIGA, Одна фраза, разные цели, Ответ А. «Хочу, чтобы посетители выставки почувствовали себя экипажем», Ответ Б. «Хочу понять, осуществима ли доставка груза к исследовательской станции», Разработка как частный случай

### Community 62 - "Работа с репозиторием JEBIGA"
Cohesion: 0.29
Nodes (7): Основное архитектурное решение, Память проекта, Перед коммитом и отправкой, Перед началом работы, Проверка каждого общего решения, Работа с репозиторием JEBIGA, Технические описания

### Community 63 - "Как собрать команду под задачу"
Cohesion: 0.29
Nodes (7): Где хранится состав, Как выбрать части сценария, Как добавить свою часть сценария, Как подключить управление, Как собрать команду под задачу, Пример с интервью, Пример с одним исполнителем

### Community 64 - "Методики интервью и проверка работы аналитика"
Cohesion: 0.29
Nodes (7): Как добавить профиль, Как проверяют актуальность, Как работает проверка, Как сравнить аналитиков, Методики, Методики интервью и проверка работы аналитика, Профили интервью

### Community 65 - "JEBIGA-NNN"
Cohesion: 0.33
Nodes (5): JEBIGA-NNN, Запрос и границы задачи, Проверки и результаты, Состав команды и назначения, Состояние, решения и следующие действия

### Community 66 - "Как проверить квалификацию исполнителя"
Cohesion: 0.33
Nodes (6): 1. Опишите задание, 2. Проведите проверку, 3. Выберите исполнителя, 4. Проверьте изменения, Испытание и допуск, Как проверить квалификацию исполнителя

### Community 67 - "JEBIGA"
Cohesion: 0.33
Nodes (6): JEBIGA, Выбор команды, Выбор подключения, Выполнение, Первый вопрос и язык заказчика, Свой адаптер

### Community 68 - "Журнал изменений JEBIGA"
Cohesion: 0.33
Nodes (6): 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24, До переименования, Журнал изменений JEBIGA

### Community 69 - "read_profile"
Cohesion: 0.11
Nodes (18): read_profile(), automation — Требуется передать часть действий системе., commerce — Нужна продажа через электронный канал., costs — Нужно сократить затраты., creative — Нужна творческая работа., education — Нужно подготовить обучение или учебный продукт., events — Нужно провести мероприятие., game — Нужно придумать, проверить или изменить игровой процесс. (+10 more)

### Community 70 - "ADR-0001. Независимость JEBIGA Core от состава команды"
Cohesion: 0.33
Nodes (6): ADR-0001. Независимость JEBIGA Core от состава команды, Границы ответственности, Критерии приёмки, Последствия для JEBIGA, Причина, Решение

### Community 71 - "ADR-0005. Границы Core, общая память и обмен данными"
Cohesion: 0.29
Nodes (7): ADR-0005. Границы Core, общая память и обмен данными, Независимая поставка, Общие данные, Причина, Проверка, Решение, Существующие данные и ограничения

### Community 72 - "Как команда управляет проектом"
Cohesion: 0.33
Nodes (6): Как команда проверяет решения, Как команда управляет проектом, Как менеджер выбирает подход, Как меняется план, Какие решения остаются за вами, С кем вы общаетесь

### Community 73 - "main"
Cohesion: 0.21
Nodes (10): assignment_lock(), execute(), InvalidLanguageCode, language_tag(), main(), open_task(), project_language(), set_language() (+2 more)

### Community 74 - "project"
Cohesion: 0.18
Nodes (10): Установка, Как выполнить задание, Как подключить Ollama или Codex CLI, Как узнать, что доступно, Когда нужен ключ API, Проверка профиля, Справочник подключений JEBIGA, project() (+2 more)

### Community 75 - "ADR-0009. Независимый аудит проекта и решение заказчика"
Cohesion: 0.40
Nodes (5): ADR-0009. Независимый аудит проекта и решение заказчика, Границы проверки, Полномочия, Причина, Решение

### Community 76 - "ADR-0010. Общий документ проекта и документы по запросу"
Cohesion: 0.40
Nodes (5): ADR-0010. Общий документ проекта и документы по запросу, Границы, Кто что получает, Причина, Решение

### Community 77 - "ADR-0016. Проверка оснований, расчётов и полномочий"
Cohesion: 0.40
Nodes (5): ADR-0016. Проверка оснований, расчётов и полномочий, Последствия, Причина, Проверка, Решение

### Community 78 - "ADR-0017. Актуальность решений и границы вопросов заказчику"
Cohesion: 0.40
Nodes (5): ADR-0017. Актуальность решений и границы вопросов заказчику, Последствия, Причина, Проверка, Решение

### Community 79 - "ADR-0018. Пакеты методик и проверка результатов"
Cohesion: 0.40
Nodes (5): ADR-0018. Пакеты методик и проверка результатов, Последствия, Причина, Проверка границ, Решение

### Community 80 - "team_catalog"
Cohesion: 0.32
Nodes (7): Протокол адаптера, git(), team_catalog(), local(), read(), register(), Как пополнить каталог

### Community 81 - "Пакеты методик"
Cohesion: 0.50
Nodes (4): Как подключить свою методику, Как принять результат, Как проверить исполнителя, Пакеты методик

### Community 82 - "ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию"
Cohesion: 0.50
Nodes (4): ADR-0008. Сотрудник проекта, назначение в команду и допуск к заданию, Последствия, Причина, Решение

### Community 83 - "ADR-0012. Уровни управления и полномочия"
Cohesion: 0.50
Nodes (4): ADR-0012. Уровни управления и полномочия, Последствия и проверка, Причина, Решение

### Community 84 - "plan/README.md"
Cohesion: 0.29
Nodes (5): Учебный журнал выставки, Как воспроизвести проверку, Как специалисты собирают план, Учебный пример. Как сократить очередь на выставку, Что увидит заказчик

### Community 85 - "Как испытать независимого аудитора"
Cohesion: 0.67
Nodes (3): Выбор среды, Как испытать независимого аудитора, Критерии для проверяющего

### Community 86 - "ollama.py"
Cohesion: 0.40
Nodes (3): api(), handle(), Формат архива

### Community 87 - "Независимый аудит проекта"
Cohesion: 0.40
Nodes (5): Как выбрать аудитора, Как проверить квалификацию и расходы, Когда нужна проверка, Независимый аудит проекта, Что видит заказчик

### Community 88 - "Память проекта, зависимости и сообщения"
Cohesion: 0.40
Nodes (5): Две области памяти, Как передать результат, Как проверить основание перед действием, Память проекта, зависимости и сообщения, Что изменит новое решение

### Community 90 - "ADR-0013. Подключаемые методологии управления"
Cohesion: 0.50
Nodes (4): ADR-0013. Подключаемые методологии управления, Последствия и проверка, Причина, Решение

### Community 91 - "ADR-0014. Управление исполнением и отклонениями"
Cohesion: 0.50
Nodes (4): ADR-0014. Управление исполнением и отклонениями, Последствия и проверка, Причина, Решение

### Community 92 - "ADR-0015. Оценка эффективности и улучшение работы"
Cohesion: 0.50
Nodes (4): ADR-0015. Оценка эффективности и улучшение работы, Последствия и проверка, Причина, Решение

### Community 93 - "Как проходит интервью"
Cohesion: 0.67
Nodes (3): Как ваш ответ меняет следующий вопрос, Как проходит интервью, Что вы получите

### Community 94 - "Источники методик JEBIGA"
Cohesion: 0.67
Nodes (3): Интервью, Источники методик JEBIGA, Управление

## Knowledge Gaps
- **45 isolated node(s):** `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect`, `jebiga_technologist`, `jebiga_ui_designer` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 471 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `checked()` connect `checked` to `jebiga.py`, `question`, `publications.py`, `teams.py`, `__init__.py`, `governance.py`, `main`, `proof`, `text`, `connections.py`, `team_catalog`, `plan.py`, `runtime.py`, `workspace.py`, `qualification.py`, `agent_brief`, `Управление проектом`?**
  _High betweenness centrality (0.126) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `checked()` (e.g. with `Как добавить методологию` and `Проверьте утверждение`) actually correct?**
  _`checked()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `jebiga_design_reviewer`, `jebiga_game_designer`, `jebiga_system_architect` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `method_sources.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09269162210338681 - nodes in this community are weakly interconnected._
- **Why does `context()` connect `context` to `JEBIGA`, `publications.py`, `Как создать и подключить свой адаптер`, `Журнал изменений JEBIGA`, `__init__.py`, `governance.py`, `project`, `team_catalog`, `Кадровая служба команды`, `Память проекта, зависимости и сообщения`, `audit.py`, `Управление проектом`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Should `TestReleases` be split into smaller, more focused modules?**
  _Cohesion score 0.09375 - nodes in this community are weakly interconnected._
- **Why does `Разработка JEBIGA` connect `Управление проектом` to `CHANGELOG.md`, `team_catalog`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._