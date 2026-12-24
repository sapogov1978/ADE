# Как JEBIGA проверяет факты

Вы говорите, что все посетители проходят через главный вход. От этого зависит, где измерять время ожидания. На плане есть вход Б. План показывает возможность прохода. В журнале охраны есть запись о проходе группы через вход Б. Эта запись опровергает исходное утверждение.

Команда показывает оба документа и объясняет, кого пропустит наблюдатель у главного входа. Аналитик задаёт вопрос о цели наблюдения.

> Измеряем ожидание всех посетителей или только тех, кто приходит самостоятельно?

## Что вы получите

- **Вывод по каждому утверждению.** Вы увидите, что удалось подтвердить или опровергнуть, где источники расходятся и каких данных не хватает.
- **Основания вывода.** В описании проблемы есть цитаты, ссылки, даты, границы применимости и обоснование уверенности. Вы сможете проверить, почему изменилось предложение команды.
- **Список решений для пересмотра.** При замене копии журнала или истечении срока проверки граф покажет, на какие решения повлияла перемена. Например, потребуется пересмотреть план наблюдения и смету.

## Как работает команда

Ведущий определяет, какие сведения меняют решение, сколько времени займёт проверка и кто её выполнит. Методику выбирают специалисты. Кадровая служба проверяет их квалификацию. Если нужного специалиста нет, команда сообщает, какие выводы пока делать нельзя.

[Исследователь](../roles/services/jebiga_researcher.toml) находит первоисточники и возражения. [Специалист по проверке фактов](../roles/services/jebiga_fact_checker.toml) сопоставляет данные и объясняет вывод. [Рецензент](../roles/services/jebiga_research_reviewer.toml) независимо сверяет каждое свидетельство. Эти задачи можно поручить действующим сотрудникам с соответствующим допуском. Автор не может принять собственную работу.

При расхождении источников команда проверяет, одинаковы ли условия наблюдения. Если источники относятся к разным сменам, команда уточняет вывод по каждой смене. Если противоречие сохраняется, оно остаётся открытым. Уверенность одного сотрудника не разрешает спор.

## Справочник методик

У каждой методики есть условия применения, ограничения, четыре шага, пример ошибки, контрольное задание и критерий оценки. В первом столбце доступны инструкции для исполнителя.

| Методика | Действия специалиста | Основания |
|---|---|---|
| [Происхождение сведений](../components/fact_checking/methods/facts/provenance.methodology) | Проследите цепочку ссылок до первичной записи. Укажите каждое промежуточное преобразование. | [W3C PROV](https://www.w3.org/TR/prov-dm/) · [SIFT](https://hapgood.us/2019/06/19/sift-the-four-moves/) · [FAIR](https://www.gofair.foundation/fair-principles) · [EFCSN](https://efcsn.com/code-of-standards/) |
| [Независимость источников](../components/fact_checking/methods/facts/source_independence.methodology) | Сопоставьте идентификаторы наборов, даты, состав выборок, округления и ссылки. | [Cochrane](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05) · [W3C PROV](https://www.w3.org/TR/prov-dm/) · [EFCSN](https://efcsn.com/code-of-standards/) · [IPCC](https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf) |
| [Поиск опровержений](../components/fact_checking/methods/facts/counterevidence.methodology) | Проверьте первоисточник и найдите сильнейшее возражение. Сохраните запросы и границу поиска. | [EFCSN](https://efcsn.com/code-of-standards/) · [FEVER](https://aclanthology.org/N18-1074/) · [Full Fact](https://fullfact.org/about/) · [SIFT](https://hapgood.us/2019/06/19/sift-the-four-moves/) |
| [Дословность цитаты и контекст](../components/fact_checking/methods/facts/quote_context.methodology) | Установите автора, дату и статус реплики. Проверьте полномочия на решение. | [W3C Web Annotation](https://www.w3.org/TR/annotation-model/) · [SIFT](https://hapgood.us/2019/06/19/sift-the-four-moves/) · [Full Fact](https://fullfact.org/about/) · [EFCSN](https://efcsn.com/code-of-standards/) |
| [Актуальность и отзыв публикации](../components/fact_checking/methods/facts/freshness.methodology) | Проверьте редакцию у владельца. Для публикации с DOI сверьте метаданные и уведомления об отзыве. | [Crossmark](https://www.crossref.org/services/crossmark/) · [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) · [W3C PROV](https://www.w3.org/TR/prov-dm/) · [EFCSN](https://efcsn.com/code-of-standards/) |
| [Проверка статистических сравнений](../components/fact_checking/methods/facts/statistical_integrity.methodology) | Восстановите числитель и знаменатель. Повторите расчёт до округления. Передайте его на независимый пересчёт. | [OSR, исследование](https://osr.statisticsauthority.gov.uk/wp-content/uploads/sites/3/2021/04/Misleadingness-Paper-2.pdf) · [OSR, рекомендации](https://osr.statisticsauthority.gov.uk/guidance/addressing-misuse-and-misinterpretation-of-official-statistics-action-guidance/) · [GRADE](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) · [Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-annex-a-analytical-methods-for-use-within-an-evaluation-html) |
| [Проверка причинного вывода](../components/fact_checking/methods/facts/causal_inference.methodology) | Перечислите причины выбора группы и параллельные изменения. Отделите их от посредников эффекта. | [Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-annex-a-analytical-methods-for-use-within-an-evaluation-html) · [ROBINS-I](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-25) · [GRADE](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) · [IPCC](https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf) |
| [Проверка ответа модели и ссылок](../components/fact_checking/methods/facts/citation_fidelity.methodology) | Сверьте заголовок, авторов и дату с издателем. Проверьте идентификатор. Сохраните доступный текст. | [FActScore](https://aclanthology.org/2023.emnlp-main.741/) · [ALCE](https://aclanthology.org/2023.emnlp-main.398/) · [FEVER](https://aclanthology.org/N18-1074/) · [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) |
| [Воспроизводимость исследования](../components/fact_checking/methods/facts/reproducibility.methodology) | Поручите другому исполнителю повтор по инструкции в разрешённой среде. Сохраните промежуточные результаты. | [ACM SIGSIM](https://sigsim.acm.org/conf/pads/2024/blog/artifact-evaluation/) · [National Academies](https://www.nationalacademies.org/read/25303/chapter/3) · [FAIR](https://www.gofair.foundation/fair-principles) · [W3C PROV](https://www.w3.org/TR/prov-dm/) |
| [Оценка уверенности в выводе](../components/fact_checking/methods/facts/confidence_assessment.methodology) | Проверьте риск смещения, точность, применимость, несогласованность и возможные неопубликованные результаты. | [IPCC](https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf) · [GRADE](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) · [Cochrane](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05) · [ROBINS-I](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-25) |

## Как читать список источников

В JEBIGA действуют собственные процедуры. Редакционные стандарты EFCSN определяют подход к проверке свидетельств. Модели W3C описывают происхождение данных и привязку цитат. Из GRADE и ROBINS-I заимствованы вопросы о качестве и применимости данных. Команда не присваивает исследованию формальную оценку по этим системам.

FEVER, FActScore и ALCE описывают способы оценки утверждений и ссылок. В JEBIGA их используют при подготовке контрольных заданий. Команда проверяет текст первоисточника. Реестр сверяет сохранённую копию. Он не отслеживает изменение внешней страницы в реальном времени.

[Руководство для команды](../.agents/skills/jebiga/references/facts.md) · [Назначение каждого источника](method-sources.md) · [Архитектурное решение](adr/0025-fact-checking.md)
