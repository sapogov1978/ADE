# Граф репозитория ADE

Откройте [graph.html](graph.html) в браузере из локальной копии. [Отчёт](GRAPH_REPORT.md) показывает группы связанных файлов и функций. [Граф в JSON](graph.json) содержит узлы и связи. [Опись Graphify](manifest.json) содержит сведения о файлах, которые обработал Graphify.

Для поиска из корня ADE выполните команды ниже.

```sh
graphify query "ade_business_analyst add_roles"
graphify explain "stock_reservation"
graphify query "interview.py profile_catalog"
```

Хук `pre-commit` собирает граф во временном каталоге из файлов в индексе Git. Graphify 0.9.96 разбирает код и структуру документов локально. [Сценарий сборки](../tools/update_graph.py) связывает роли TOML с функцией `add_roles()`. Связи `supports` показывают, каким ролям можно назначить каждую экспертизу. Сценарий связывает общие области и профили интервью с функциями `method()` и `read_profile()`. После этого Graphify строит отчёт и представление для браузера.

Для ручной проверки подготовьте изменения через `git add` и выполните `python3 tools/update_graph.py --test`. Команда обновляет четыре файла графа. Хук включает их в коммит. Локальные запросы и служебные файлы остаются вне Git.

Граф показывает структуру ADE. ПМ ведёт граф вопросов и решений каждой задачи отдельно в `interview.sqlite`. См. [методику интервью](../.agents/skills/ade/references/interview.md).
