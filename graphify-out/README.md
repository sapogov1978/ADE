# Граф репозитория JEBIGA

Откройте [graph.html](graph.html) в браузере из локальной копии. [Отчёт](GRAPH_REPORT.md) показывает группы связанных файлов и функций. [Граф в JSON](graph.json) содержит узлы и связи. [Опись Graphify](manifest.json) содержит сведения о файлах, которые обработал Graphify.

Для поиска из корня JEBIGA выполните команды ниже.

```sh
graphify query "jebiga_business_analyst add_roles"
graphify explain "stock_reservation"
graphify query "interview.py profile_catalog"
graphify query "compose.py component.toml"
```

[Сценарий сборки](../tools/update_graph.py) собирает граф во временном каталоге из файлов в индексе Git. Graphify 0.9.96 разбирает код и структуру документов локально. Сценарий связывает роли TOML с функцией `add_roles()`. Связи `uses` показывают зависимости частей сценария и методики. Связи `requires` показывают необходимые роли. Граф связывает шаблоны документов с функцией `template()`. Связи `supports` показывают, каким ролям можно назначить каждую экспертизу. Сценарий связывает общие области и профили интервью с функциями `method()` и `read_profile()`. После этого Graphify строит отчёт и представление для браузера.

Для ручной проверки подготовьте изменения через `git add`. Затем проверьте файлы из индекса и добавьте результаты сборки в коммит.

```sh
python3 tools/update_graph.py --test
git add -- graphify-out/GRAPH_REPORT.md graphify-out/graph.json graphify-out/graph.html graphify-out/manifest.json
```

Граф показывает структуру JEBIGA. ПМ ведёт граф вопросов и решений каждой задачи отдельно в `interview.sqlite`. См. [методику интервью](../teams/development/methods/interview/interview.md).
