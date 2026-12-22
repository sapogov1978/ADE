![ADE — платформа для команд ИИ-агентов](docs/ade.svg)

<p align="center"><strong>7&nbsp;адаптеров</strong> &nbsp;·&nbsp; <strong>29&nbsp;ролей</strong> &nbsp;·&nbsp; <strong>2&nbsp;общие&nbsp;экспертизы</strong> &nbsp;·&nbsp; <strong>4&nbsp;профиля&nbsp;интервью</strong></p>

**ADE — платформа для команд ИИ-агентов.** Опишите, чего хотите добиться. Подключите [готовую команду разработки](CONCEPT.md#команда-разработки) или соберите свою.

## Что даёт ADE

- **Поручайте работу команде.** Менеджер подбирает [сотрудников](.agents/skills/ade/references/employees.md) и проверяет допуск к каждому заданию. Выбирать модель заново не нужно. [Доступные подключения](.agents/skills/ade/references/runtime.md) включают Codex CLI, Ollama, Qwen, Grok, DeepSeek, Claude и Gemini.
- **Начните с идеи.** Команда уточнит цель и предложит [следующий шаг](docs/qualification-examples.md). Заранее перечислять специалистов не нужно.
- **Договоритесь о результате.** Определите вместе с командой, как проверить успех. Если требования изменятся, пересмотрите зависимые решения.
- **Узнайте, кому поручить работу.** ADE [сравнит кандидатов](.agents/skills/ade/references/qualification.md) по результатам проверок и покажет, какие умения ещё нужно подтвердить.
- **Контролируйте расходы.** ADE покажет, на какие варианты хватит средств. [Примеры смет](.agents/skills/ade/references/budget.md#примеры-смет).
- **Переносите свои методики между проектами.** [Один файл экспертизы](expertise/stock_reservation.toml) подскажет аналитику, какие правила уточнить, а тестировщику — какие случаи проверить. [Новую редакцию](docs/adr/0002-staffing.md#жизненный-цикл-компетенции) команда испытает до применения.
- **Продолжайте работу в новом чате.** Укажите номер задачи. Команда найдёт в карточке принятые решения и следующий шаг.

## Как устроена платформа

ADE Core хранит задачи, [решения, связи и сообщения](.agents/skills/ade/references/workspace.md). Команда выбирает участников и сценарий. [Модуль управления](docs/core.md#модуль-управления) добавляет подбор, допуски и бюджет. [Разрешения](docs/usage.md#кто-подбирает-команду) определяют, когда ADE может менять состав, обучать агентов и обновлять их методики.

```mermaid
flowchart TB
    core(["ADE Core"]) --- team("Команда<br/>.team")
    team -->|Состав команды| agent("Агенты<br/>.agent")
    core -->|Запуск задания| adapter("Адаптер исполнения")
    adapter --> modelNode("Модель")
    core -.->|По выбору проекта| rules("Модуль управления")
    team -.->|По запросу| service("Кадровая служба")
    service -.->|Подбор и обучение| agent
    team -->|Порядок работы| workflow("Сценарий<br/>.workflow")
    agent -->|Методы каждого агента| expertise("Экспертизы<br/>.expertise")

    classDef platform fill:#102640,stroke:#62CEFF,stroke-width:2px,color:#FFFFFF
    classDef component fill:#E6FBF5,stroke:#21AC90,color:#103C39
    classDef process fill:#F0ECFF,stroke:#9981E7,color:#31245B
    class core platform
    class agent,expertise,service,rules,adapter,modelNode component
    class workflow,team process
```

В ядре нет обязательных ролей. Чтобы собрать свою команду, добавьте [файлы расширений](.agents/skills/ade/references/extensions.md) в `.ade/extensions/`.

## Как скачать

Понадобятся Git, Python 3.11+ и доступ к закрытому репозиторию.

```sh
git clone https://github.com/sapogov1978/ADE.git ~/ADE
```

## Как запустить

**В Codex** подключите готовую команду разработки из корня проекта.

```sh
python3 ~/ADE/install.py .
```

Откройте новый чат Codex в этом проекте. Отправьте `ADE` отдельно или вместе с описанием задачи.

> ADE Мы дважды продаём последний экземпляр товара через сайт и по телефону. Хочу это исправить.

Аналитик уточнит, какой заказ получает последний экземпляр. Менеджер предложит способ проверки и объяснит, кому поручить работу. По умолчанию каждое изменение состава или методики требует вашего согласия.

**Без Codex** подключите тот же каталог через командную строку. Для [выбора модели](.agents/skills/ade/references/runtime.md) используйте `runtime add`.

```sh
python3 ~/ADE/install.py --no-chat .
python3 .agents/skills/ade/scripts/ade.py list
```

## Подробнее

[Интервью и задачи](docs/usage.md) · [Как добавить свой адаптер](.agents/skills/ade/references/adapters.md) · [Как собрать свою команду](.agents/skills/ade/references/extensions.md) · [Автономный Core](docs/core.md) · [Разработка ADE](docs/development.md)
