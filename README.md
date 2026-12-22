![ADE — платформа для команд ИИ-агентов](docs/ade.svg)

<p align="center"><strong>29&nbsp;ролей в каталоге</strong> &nbsp;·&nbsp; <strong>7&nbsp;адаптеров</strong> &nbsp;·&nbsp; <strong>Python&nbsp;3.11+</strong></p>

**ADE — платформа для команд ИИ-агентов.** Опишите задачу своими словами. Менеджер организует работу команды, а вы согласуете результат каждого этапа.

> ADE, хочу исключить двойную продажу билетов. Сейчас сайт и касса могут одновременно продать последнее место.

## Что даёт ADE

- **Согласуйте правила.** Аналитик уточнит, когда снимать билет с продажи — при бронировании или после оплаты. Команда предложит проверку с двумя одновременными заявками.
- **Доверьте подбор специалистов ADE.** Кадровая служба проверит навыки сотрудников. При необходимости она предложит обучение или наём.
- **Сравните затраты.** Менеджер покажет [сметы](.agents/skills/ade/references/budget.md#примеры-смет) и объяснит, на какие варианты хватит бюджета.
- **Продолжите в новом чате.** По номеру задачи менеджер найдёт принятые решения и покажет, что осталось согласовать.

## Как работает платформа

[Ядро ADE Core](docs/core.md) хранит задачи, решения, связи и сообщения. Ядро работает без обязательных ролей и сценариев. Подключите готовую команду или [соберите свою](.agents/skills/ade/references/extensions.md) из агентов, экспертиз и сценариев.

```mermaid
flowchart TB
    core(["ADE Core"])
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

Сценарий задаёт порядок работы команды. Роль описывает обязанности. При найме менеджер указывает роль в [профиле сотрудника](.agents/skills/ade/references/employees.md). Там же он выбирает модель или ручную передачу заданий. Например, два тестировщика могут использовать разные модели и методики.

Менеджер проверяет [допуск к каждому заданию](.agents/skills/ade/references/qualification.md). Вам не нужно каждый раз выбирать модель. ADE поддерживает [Codex CLI, Ollama, Qwen, Grok, DeepSeek, Claude и Gemini](.agents/skills/ade/references/runtime.md). Для других подключений можно [добавить свой адаптер](.agents/skills/ade/references/adapters.md).

## Как скачать

Для установки нужны Git и Python 3.11 или новее. Скачайте ADE в отдельный каталог.

```sh
git clone https://github.com/sapogov1978/ADE.git ~/ADE
```

## Как запустить

Выполните команду в корневом каталоге своего проекта. Сохраните `~/ADE` после установки. Проект читает оттуда роли и команды.

```sh
python3 ~/ADE/install.py .
```

Откройте новый чат Codex в проекте. Напишите `ADE`. Менеджер спросит о вашей цели. Можно сразу описать задачу после слова `ADE`, как в примере выше.

По умолчанию ADE подключает [модуль управления](docs/core.md#модуль-управления) и выбирает [команду разработки](CONCEPT.md#команда-разработки). Для первой задачи менеджер создаст карточку и предложит назначить аналитика. После вашего согласия и проверки квалификации аналитик начнёт интервью.

<details>
<summary><strong>Запуск без Codex</strong></summary>

В новом проекте выполните следующие команды вместо установки с чатом.

```sh
python3 ~/ADE/install.py --no-chat .
python3 .agents/skills/ade/scripts/ade.py new
```

Команда `new` создаёт карточку задачи. В этом режиме вы ведёте диалог самостоятельно и передаёте задания [через адаптер или вручную](.agents/skills/ade/references/runtime.md).

</details>

## Подробнее

[Работа с задачами](docs/usage.md) · [Память и граф решений](.agents/skills/ade/references/workspace.md) · [Модели и ключи](.agents/skills/ade/references/runtime.md) · [Агенты и экспертизы](.agents/skills/ade/references/extensions.md) · [Разработка ADE](docs/development.md)
