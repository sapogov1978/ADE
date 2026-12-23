# Как аналитик выбирает следующий вопрос

Опишите идею своими словами. Команда сама выбирает профиль и методику. Профиль задаёт темы проверки. Методика помогает разобрать конкретный пробел. Допуск к заданию зависит от результатов испытания сотрудника.

Например, вы уже сказали, что во второй таблице игрок сравнивает результат с другими игроками. Аналитик сохраняет решение о составе таблицы. Вопрос «Чьи результаты попадут во вторую таблицу?» повторяет это решение. Остаётся другой вопрос.

> Если один игрок провёл десять раундов, сколько мест он может занять в общей таблице?

Ответ определит, какие результаты попадут в рейтинг. Аналитик проверяет это до отправки вопроса. Возможные ответы и служебные оценки остаются в графе. В конце каждой темы вы сможете дополнить рассказ.

## Профили интервью

Можно сочетать несколько [профилей](../components/interview/methods/interview/profiles/). Для задачи «Хочу построить космолёт» сначала уточните назначение. Для декорации подойдёт творческий профиль. Для действующего аппарата проверьте условия эксплуатации и доступность специалистов. Если подходящего исполнителя нет, укажите границу доступной работы.

| Направление | Профили |
| --- | --- |
| Продукт и продажи | Новый продукт `product`, рынок `market`, электронная коммерция `commerce` |
| Работа организации | Процесс `process`, автоматизация `automation`, затраты `costs` |
| Объекты и поставки | Физическое проектирование `physical_design`, производство `manufacturing`, логистика `logistics` |
| Знания | Исследование для принятия решения `research`, научное исследование `science`, обучение `education` |
| Взаимодействие с аудиторией | Творческая работа `creative`, мероприятия `events`, игры `game` |
| Программные системы | Программное обеспечение `software`, интеграция `integration` |

Для незнакомой темы используйте общие области `core` и добавьте недостающие области через `area`. Если нужны профессиональные знания, передайте запрос кадровой службе. Для оценки спроса у заказчика уточняют решение, которое зависит от исследования. Спрос проверяет специалист.

## Методики

Выбирайте приём по тому, что осталось неясным. После каждого ответа пересматривайте выбор. В первом столбце приведены источники. В третьем столбце доступны инструкции, границы применения, примеры, условия завершения и контрольные задания.

| Методика | Когда применять | Сигнал и файл |
| --- | --- | --- |
| [Jobs to Be Done](https://www.christenseninstitute.org/video/what-is-jobs-to-be-done-theory/) | Заказчик назвал продукт или инструмент без цели. | [`solution`](../components/interview/methods/interview/analysis/jobs_to_be_done.expertise) |
| [Five Whys](https://www.lean.org/lexicon-terms/5-whys/) | Известен симптом, причина спорна. | [`cause`](../components/interview/methods/interview/analysis/five_whys.expertise) |
| [Critical Incident Technique](https://www.nngroup.com/articles/critical-incident-technique/) | Вместо наблюдения собеседник обобщает опыт. | [`vague`](../components/interview/methods/interview/analysis/critical_incident.expertise) |
| [Laddering](https://www.uxmatters.com/mt/archives/2009/07/laddering-a-research-interview-technique-for-uncovering-core-values.php) | Важность конкретного свойства непонятна. | [`value`](../components/interview/methods/interview/analysis/laddering.expertise) |
| [Example Mapping](https://cucumber.io/blog/bdd/example-mapping-introduction/) | Одно правило допускает разные толкования. | [`ambiguity`](../components/interview/methods/interview/analysis/example_mapping.expertise) |
| [Event Storming](https://www.eventstorming.com/) | Неясны порядок событий или передача работы. | [`sequence`](../components/interview/methods/interview/analysis/event_storming.expertise) |
| [Decision Tables](https://camunda.com/dmn/) | Результат зависит от сочетания условий. | [`conditions`](../components/interview/methods/interview/analysis/decision_tables.expertise) |
| [Gap Analysis](https://online.hbs.edu/blog/post/gap-analysis) | Текущее состояние и цель смешаны. | [`difference`](../components/interview/methods/interview/analysis/gap_analysis.expertise) |
| [Assumption Mapping](https://www.strategyzer.com/library/how-assumptions-mapping-can-focus-your-teams-on-running-experiments-that-matter) | Решение опирается на неподтверждённое утверждение. | [`assumption`](../components/interview/methods/interview/analysis/assumption_mapping.expertise) |
| [Stakeholder Analysis](https://analysisfunction.civilservice.gov.uk/policy-store/stakeholder-mapping/) | Участники по-разному понимают результат. | [`authority`](../components/interview/methods/interview/analysis/stakeholder_analysis.expertise) |
| [Pre-mortem](https://hbr.org/2007/09/performing-a-project-premortem) | Возможное последствие отказа меняет границы работы. | [`failure`](../components/interview/methods/interview/analysis/pre_mortem.expertise) |
| [Quality Attribute Scenarios](https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/) | Требование сформулировано как «быстро», «удобно» или «надёжно». | [`quality`](../components/interview/methods/interview/analysis/quality_attribute_scenarios.expertise) |

## Как работает проверка

После [сборки команды](../components/README.md) с `--part interview` используйте копию инструмента в задаче. Подставьте её номер. Ведущий выполняет эти действия от имени команды.

```sh
tool=.jebiga/tasks/JEBIGA-001/team/tools/interview.py
python3 "$tool" start
python3 "$tool" profiles
python3 "$tool" techniques
python3 "$tool" techniques --signal ambiguity
```

При необходимости назначьте методику при сборке через `--expertise jebiga_business_analyst=example_mapping`. В действующей задаче для обучения применяйте [правила кадровой службы](../.agents/skills/jebiga/references/staffing.md). Методики развивают компетенцию `discovery`. После изменения инструкций проверьте [допуск](../.agents/skills/jebiga/references/qualification.md) к `DISCOVERY`.

Ведущий записывает [проверку вопроса](../components/interview/methods/interview/interview.md#перед-каждым-содержательным-вопросом) в граф до отправки. Аналитик определяет смысл и присваивает одинаковому решению один ключ. В примере ключ `ranking.audience` обозначает состав таблицы, а `ranking.per_player` обозначает число мест на игрока. При изменении ответа граф открывает зависимые решения для проверки.

Программа блокирует совпадение ключей, дословные повторы, незаполненные проверки и одинаковые последствия. Если аналитик пропустил известное решение или обозначил его другим ключом, перефразированный вопрос может пройти. Понятность и нейтральность оценивают аналитик и ведущий.

## Как проверяют актуальность

При начале и возобновлении интервью `start` запрашивает только публичные страницы из [реестра](../components/interview/methods/interview/sources.json). Запросы не содержат текст задачи. Для работы без сети выполните `start --offline`. В этом режиме актуальность без действующей проверки остаётся неизвестной.

Для каждой задачи программа повторяет проверку через семь суток при следующем запуске. После ошибки доступа она повторяет попытку через сутки. При изменении каталога проверка начинается заново. Результат хранится в `method-sources.json` и `method-sources.md` в задаче. Обычные вопросы не вызывают сетевых запросов.

Изменение текста страницы служит поводом сверить методику. Ведущий проверяет изменённый источник и организует испытание сотрудника по заданию `trial`. Исправления выпускают в новой версии компонента. Действующая задача сохраняет снимок. Проверка страницы и автоматический тест программы сами по себе не подтверждают квалификацию сотрудника.

## Как сравнить аналитиков

В репозитории есть [18 контрольных случаев](../tests/interview_cases.json). Запускайте команды из корня JEBIGA. Сохраняйте результаты в локальном каталоге проекта.

```sh
mkdir -p .jebiga/trials
python3 tools/interview_benchmark.py prompts > .jebiga/trials/prompts.json
python3 tools/interview_benchmark.py form > .jebiga/trials/review.json
```

1. Подготовьте отдельный проект и команду по цели каждого испытания. Передайте испытуемому только один исходный запрос. Исключите доступ к эталонам и прошлым прогонам.
2. Сохраните одинаковые исходные условия для сравнения. При изменении модели оставьте прежний набор методик. При проверке методики оставьте прежнюю модель. Для сравнения интервью используйте один сценарий ответов заказчика.
3. Передайте независимому проверяющему копию бланка и протокол. Укажите сотрудника `agent`, модель `model`, версии методик `methods` и проверяющего `reviewer`.
4. Для каждого случая сохраните текст интервью и черновика в `transcript`. Для каждого скрытого требования `hidden` и противоречия `conflicts` приведите точную выдержку из вывода аналитика. При пропуске укажите `false`.
5. Перечислите вопросы в `questions`. Пример записи — `{"quote":"Что требуется изменить?","issues":[]}`. Для лишнего вопроса укажите `irrelevant`, для повтора `repeat`, для ошибки адресата `wrong_recipient`. Один вопрос может иметь несколько недостатков.
6. Включите цитаты с необоснованными предположениями в `unsupported`. Запишите число замечаний к черновику в `comments`. Укажите `input_tokens` и `output_tokens` по данным поставщика. Если данных нет, оставьте `null`. Стоимость в токенах останется неизвестной.
7. Сохраните бланки как `a.json` и `b.json`. Выполните команду сравнения.

```sh
python3 tools/interview_benchmark.py compare .jebiga/trials/a.json .jebiga/trials/b.json
```

Раздел `metrics` содержит суммы, `gaps` — пропуски по случаям. В `delta` программа вычитает результаты первого прогона из каждого следующего. Сравнивайте показатели отдельно. Проверяющий отвечает за смысл оценок. Программа сверяет состав случаев, наличие цитат и версию набора.

Чтобы расширить набор, добавьте случай с уникальным номером, исходным запросом, контрольными профилем и методикой, скрытыми требованиями, противоречиями и примером нежелательного поведения. Можно передать свой файл через `--suite ПУТЬ` перед именем команды. При изменении набора повторите оба прогона.
