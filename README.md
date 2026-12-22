![JEBIGA — платформа для команд ИИ-агентов](docs/jebiga.svg)

<p align="center"><strong>Joint Environment for Building, Integrating and Governing Agents</strong></p>

<p align="center"><strong>29&nbsp;ролей в каталоге</strong> &nbsp;·&nbsp; <strong>7&nbsp;адаптеров</strong> &nbsp;·&nbsp; <strong>Python&nbsp;3.11+</strong></p>

**JEBIGA — единая среда для создания, интеграции и управления ИИ-агентами.** Опишите задачу своими словами. Менеджер организует работу команды, а вы согласуете результат каждого этапа.

> JEBIGA, хочу исключить двойную продажу билетов. Сейчас сайт и касса могут одновременно продать последнее место.

## Что даёт JEBIGA

- **Согласуйте правила.** Аналитик уточнит, когда снимать билет с продажи — при бронировании или после оплаты. Команда предложит проверку с двумя одновременными заявками.
- **Доверьте подбор специалистов JEBIGA.** Кадровая служба проверит навыки сотрудников. При необходимости она предложит обучение или наём.
- **Сравните затраты.** Менеджер покажет [сметы](.agents/skills/jebiga/references/budget.md#примеры-смет) и объяснит, на какие варианты хватит бюджета.
- **Продолжите в новом чате.** По номеру задачи менеджер найдёт принятые решения и покажет, что осталось согласовать.

## Как работает платформа

[Ядро JEBIGA Core](docs/core.md) хранит задачи, решения, связи и сообщения. Ядро работает без обязательных ролей и сценариев. Подключите готовую команду или [соберите свою](.agents/skills/jebiga/references/extensions.md) из агентов, экспертиз и сценариев.

```mermaid
flowchart TB
    core(["JEBIGA Core"])
    core --- team["Команда · .team<br/>Сценарий · .workflow"]
    core --- management["Модуль управления<br/>Квалификация и бюджет"]
    team -->|Назначение в команду| employee["Сотрудник"]
    management -->|Допуск к заданию| employee
    employee --> roleNode["Роль · .agent"]
    employee --> methods["Экспертизы · .expertise"]
    employee --> execution["Модель через адаптер<br/>или ручная передача"]

    classDef platform fill:#102640,stroke:#62CEFF,stroke-width:2px,color:#FFFFFF
    classDef component fill:#E6FBF5,stroke:#21AC90,color:#103C39
    classDef process fill:#F0ECFF,stroke:#9981E7,color:#31245B
    class core,employee platform
    class roleNode,methods,execution component
    class team,management process
```

Сценарий задаёт порядок работы команды. Роль описывает обязанности. При найме менеджер указывает роль в [профиле сотрудника](.agents/skills/jebiga/references/employees.md). Там же он выбирает модель или ручную передачу заданий. Например, два тестировщика могут использовать разные модели и методики.

Менеджер проверяет [допуск к каждому заданию](.agents/skills/jebiga/references/qualification.md). Вам не нужно каждый раз выбирать модель. JEBIGA поддерживает [Codex CLI, Ollama, Qwen, Grok, DeepSeek, Claude и Gemini](.agents/skills/jebiga/references/runtime.md). Для других подключений можно [добавить свой адаптер](.agents/skills/jebiga/references/adapters.md).

## Как скачать

Для установки нужны Git и Python 3.11 или новее. Скачайте JEBIGA в отдельный каталог.

```sh
git clone https://github.com/sapogov1978/JEBIGA.git ~/JEBIGA
```

## Как запустить

Выполните команду в корневом каталоге своего проекта. Сохраните `~/JEBIGA` после установки. Проект читает оттуда роли и команды.

```sh
python3 ~/JEBIGA/install.py .
```

Откройте новый чат Codex в проекте. Напишите `JEBIGA` или сразу опишите задачу после этого слова.

При первом запуске JEBIGA спросит, на каком языке вести проект. Язык вопроса зависит от настроек интерфейса или среды. Если определить язык не удастся, JEBIGA спросит по-английски.

> What language would you like to work in?

Ответьте, например, «На русском». JEBIGA запомнит [язык проекта](docs/usage.md#язык-заказчика). Команда проведёт интервью, обсудит работу и подготовит результаты на этом языке. Если вы уже описали задачу, повторять её не придётся.

По умолчанию JEBIGA подключает [модуль управления](docs/core.md#модуль-управления) и выбирает [команду разработки](CONCEPT.md#команда-разработки). Для первой задачи менеджер создаст карточку и предложит назначить аналитика. После вашего согласия и проверки квалификации аналитик начнёт интервью.

<details>
<summary><strong>Запуск без Codex</strong></summary>

В новом проекте выполните следующие команды вместо установки с чатом.

```sh
python3 ~/JEBIGA/install.py --no-chat .
python3 .agents/skills/jebiga/scripts/jebiga.py language ru
python3 .agents/skills/jebiga/scripts/jebiga.py new
```

Команда `new` создаёт карточку задачи. В этом режиме вы ведёте диалог самостоятельно и передаёте задания [через адаптер или вручную](.agents/skills/jebiga/references/runtime.md).

</details>

## Подробнее

[Переход с ADE](docs/usage.md#переход-с-ade) · [Задачи](docs/usage.md) · [Память и граф](.agents/skills/jebiga/references/workspace.md) · [Модели и ключи](.agents/skills/jebiga/references/runtime.md) · [Агенты и экспертизы](.agents/skills/jebiga/references/extensions.md) · [Разработка](docs/development.md)
