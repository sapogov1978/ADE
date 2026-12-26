"""Проверить пакеты JEBIGA и собрать справочник источников из снимка репозитория."""

import argparse
from pathlib import Path
import sys
import tomllib
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/jebiga/scripts"))
sys.path.insert(0, str(ROOT / "components/interview/tools"))
import techniques
from policy import governance, practice
from policy.monitor import watch

GUIDE = ROOT / "docs/method-sources.md"
CACHE = ROOT / ".jebiga/method-watch"
SECTIONS = {
    "management": ("Управление", "management_methods/methods/management", ".methodology"),
    "interview": ("Интервью", "interview/methods/interview/analysis", ".expertise"),
    "staffing": ("Кадровая служба", "recruiting/methods/staffing", ".methodology"),
    "finance": ("Финансы", "finance/methods/finance", ".methodology"),
    "marketing": ("Маркетинг и управление продажами", "marketing/methods/marketing", ".methodology"),
    "engineering": ("Инженерная служба", "", ".methodology"),
    "publishing": ("Подготовка документов", "publishing/methods/publishing", ".methodology"),
    "facts": ("Проверка фактов", "fact_checking/methods/facts", ".methodology"),
}


def engineering_sections():
    for file in sorted((ROOT / "components").glob("*/component.toml")):
        part = tomllib.loads(file.read_text(encoding="utf-8"))
        if "engineering" in part.get("needs", []) or "software" in part.get("needs", []):
            if part.get("optional_methods"):
                yield part["name"], part["description"]


def sections():
    for domain, (title, folder, ext) in SECTIONS.items():
        if domain == "engineering":
            for name, heading in engineering_sections():
                yield domain, heading, f"{name}/methods/{name}", ext
        else:
            yield domain, title, folder, ext


def packages():
    files = {}
    for domain, _, path, ext in sections():
        folder = ROOT / "components" / path
        for p in folder.glob("*" + ext):
            raw = p.read_text(encoding="utf-8")
            if ext == ".methodology" and governance.method(raw, p.name).get("domain", "management") != domain:
                raise ValueError("Проверьте область применения " + p.name)
            files[str(p)] = raw
    library = practice.catalog(files)
    if len(library) != sum(p.endswith(".methodology") for p in files) + len(techniques.catalog()):
        raise ValueError("У каждого метода в поставке должна быть своя процедура.")
    path = ROOT / "components/qualification/methods/qualification/competencies.toml"
    criteria = tomllib.loads(path.read_text(encoding="utf-8"))["competencies"]
    for item in library.values():
        for name, level in item["required"].items():
            if name == item["practice"]["skill"]:
                level = max(3, level)
            if len(criteria.get(name, {}).get("levels", [])) < level:
                raise ValueError("Проверьте критерии компетенции " + name)
    return library


def pattern_groups(links):
    """Отделить ссылки на паттерны от общей литературы независимо от порядка."""
    groups = {"Порождающие": [], "Структурные": [], "Поведенческие": []}
    sources = []
    for ref in links:
        group, _, text = ref["focus"].partition(" · ")
        if group in groups:
            label, details = text.split(" · ", 1)
            groups[group].append((label, ref["url"], details))
        else:
            sources.append(ref)
    return sources, groups


def render(library):
    lines = ["# Источники методик JEBIGA", "",
             "Специалисты сами выбирают методики. Здесь можно проверить, на какие материалы опирается команда. В каждом пакете приведены порядок действий, примеры и условия повторной проверки.", "",
             "Процедуры, ограничения и контрольные задания подготовлены для JEBIGA. Часть ссылок ведёт на карточку публикации или описание издателя. Для доступа к полному тексту может потребоваться подписка. Дата в таблице относится к редакции пакета.", "",
             "Если сайт издателя недоступен, найдите нужный вопрос в последнем столбце. Например, для PMBOK Guide там отдельно указаны материалы по седьмому и восьмому изданиям. Монитор проверяет каждый адрес отдельно. Доступность обзора не подтверждает актуальность оригинала.", "",
             "См. [как применять методику](../.agents/skills/jebiga/references/practices.md) и [как проверить изменения источников](development.md#проверка-источников-методик)."]
    for domain, title, folder, ext in sections():
        lines += ["", "## " + title, ""]
        if domain == "engineering":
            lines += ["[Справочник инженерной службы](engineering-guide.md)", ""]
        if folder == "handmade/methods/handmade":
            lines += ["[Подбор процедуры и примеры](engineering/handmade.md)", ""]
        if domain == "marketing":
            lines += ["[Команда выбирает методики](marketing-guide.md#как-команда-выбирает-методику) по цели и данным задачи.", ""]
        if domain == "staffing":
            lines += ["[Кадровая служба](staffing-guide.md) сверяет рекомендации с условиями работы и результатами испытаний. Порядок ссылок не задаёт приоритет.", "",
                      "| Пакет и дата проверки | Источники и их применение |", "| --- | --- |"]
        else:
            lines += ["| Пакет и дата проверки | Основной источник | Дополнительные материалы и их применение |",
                      "| --- | --- | --- |"]
        for name, row in sorted(library.items()):
            if row.get("domain", "management" if "family" in row else "interview") != domain:
                continue
            link = f"{folder}/{name}{ext}"
            if domain == "engineering" and not (ROOT / "components" / link).is_file():
                continue
            materials = practice.sources(row) if domain == "staffing" else row["practice"]["references"]
            if name == "object_patterns":
                materials, _ = pattern_groups(materials)
                materials.append(dict(focus="Справочник паттернов", url="engineering/architecture/object_patterns.md"))
            refs = "<br>".join(f'[{r["focus"]}]({r["url"]})' for r in materials)
            label = row.get("title", row.get("description"))
            primary = "" if domain == "staffing" else f'[{urlsplit(row["source"]).hostname}]({row["source"]}) | '
            lines.append(f'| [{label}](../components/{link}) · {row["checked"]} | {primary}{refs} |')
    return "\n".join(lines) + "\n"


def architecture_guides(library):
    yield from engineering_guides(library, "architecture", "Системный архитектор")


def game_guides(library):
    yield from engineering_guides(library, "mobile_games", "Разработка игр")


def handmade_guides(library):
    yield from engineering_guides(library, "handmade", "Инженерные методы Handmade")


def engineering_guides(library, section, heading):
    """Собрать страницы из процедур и обоих профилей той же редакции."""
    folder = ROOT / "components" / section / "methods" / section
    for file in sorted(folder.glob("*.methodology")):
        name = file.stem
        row = library[name]
        proc = row["practice"]
        author = tomllib.loads(file.with_suffix(".toml").read_text(encoding="utf-8"))
        reviewer = tomllib.loads((folder / f"verify_{name}.toml").read_text(encoding="utf-8"))
        links = practice.sources(row)
        prefix = "../../../" + folder.relative_to(ROOT).as_posix()
        lines = [
            f'# {row["title"]}', "",
            f'[{heading}](../{section}.md) · Редакция {row["version"]} от {row["checked"]}', "",
            f'**{author["decision"]}**', "", proc["principle"], "",
            f'[Основной источник]({row["source"]}) · {proc["source_focus"]}', "",
            "## Границы применения", "", proc["terms"], "",
            "**Исходные данные**", "", proc["inputs"], "",
            "**Ограничения и другой способ работы**", "", proc["limits"], "", proc["fallback"], "",
            "## Порядок работы в JEBIGA" if section in ("mobile_games", "handmade") else "## Порядок работы", "",
            "| Шаг | Действие | Что сохранить | Как проверить |", "| ---: | --- | --- | --- |",
        ]
        for number, step in enumerate(proc["steps"], 1):
            lines.append(f'| {number} | {step["action"]} | {step["output"]} | {step["check"]} |')
        if name == "object_patterns":
            lines.extend(["", "## Справочник объектных паттернов", "",
                          "Название открывает подробное описание. Во втором столбце изложена суть паттерна. В третьем приведены учебные проверки JEBIGA."])
            links, groups = pattern_groups(links)
            for title, group in groups.items():
                lines.extend(["", "### " + title, "", "| Паттерн и источник | Когда применять | Проверка JEBIGA |",
                              "| --- | --- | --- |"])
                for label, url, details in group:
                    condition, _, check = details.partition(" Проверка JEBIGA — ")
                    if not condition.strip() or not check.strip():
                        raise ValueError(f"Разделите описание паттерна {label} и проверку JEBIGA.")
                    lines.append(f"| [{label}]({url}) | {condition} | {check} |")
        lines.extend(["", "## Пример", "", proc["example"], "", "### Ошибка", "",
                      proc["counterexample"], "", "## Результат", "", row["output"] + ".", "", row["revisit"],
                      "", "### Независимая проверка", "", reviewer["result"]])
        if name == "queue_delivery":
            lines.extend(["", "[Запустить опыт с потерей подтверждения](../../../examples/architecture)"])
        lines.extend(["", "## Проверка квалификации", "", "Учебный случай для этой процедуры JEBIGA.", "",
                      row["trial"], "", "**Критерий зачёта**", "", proc["pass"], "",
                      "## Дополнительные источники", ""])
        lines.extend(f'- [{ref["focus"]}]({ref["url"]})' for ref in links[1:])
        if section in ("mobile_games", "handmade"):
            conditions = ", ".join(f"`{key}`" for key in row["when"])
            exclusions = ", ".join(f"`{key}`" for key in row["exclude"])
            lines.extend(["", "## Подбор по материалам проекта", "",
                          f'В режиме `--facts` команда подтверждает все условия {conditions}. '
                          f'Препятствия для выбора — {exclusions}.', "",
                          f'Для сборки укажите `--pick {section}.{name}`. '
                          f'Задания автора и проверяющего — `{author["task"]}` и `{reviewer["task"]}`.'])
            if row.get("calculation_required"):
                lines.extend(["", "Для независимого пересчёта нужен доступ `calculation_review`."])
            if "specialization" in row["evidence"]:
                lines.extend(["", "Для обоих заданий приложите решение о технологии через `--specialization`."])
                if row["evidence"].get("inputs"):
                    lines.extend(["", "Свяжите с решением отдельные файлы правил, модели и контрольных случаев."])
        lines.extend(["", f'[Пакет]({prefix}/{file.name}) · [Задание автора]({prefix}/{name}.toml) · '
                          f'[Задание проверяющего]({prefix}/verify_{name}.toml)'])
        if section == "handmade":
            lines.extend(["", f'[Экспертиза для обучения](../../../expertise/{name}.toml) · '
                          '[Учебный стенд](../../../examples/handmade/README.md)'])
        yield ROOT / "docs/engineering" / section / (name + ".md"), "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Обновить таблицу источников и страницы процедур")
    parser.add_argument("--online", action="store_true", help="Сверить страницы из проверенного репозитория")
    args = parser.parse_args()
    library = packages()
    guides = {GUIDE: render(library), **dict(architecture_guides(library)), **dict(game_guides(library)),
              **dict(handmade_guides(library))}
    for path, guide in guides.items():
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(guide, encoding="utf-8")
        if not path.is_file() or path.read_text(encoding="utf-8") != guide:
            raise SystemExit(f"Сверьте источники и обновите {path.name} через --write.")
    print("Методик", len(library), "шагов", sum(len(v["practice"]["steps"]) for v in library.values()))
    if args.online:
        import jebiga
        import runtime
        CACHE.parent.mkdir(exist_ok=True)
        with jebiga.assignment_lock(CACHE.parent, "knowledge.lock"):
            report = watch(library, CACHE)
            if not (CACHE / "catalog.json").exists():
                runtime.save(CACHE / "catalog.json", library)
            delivery = jebiga.policy.knowledge.status(jebiga, CACHE, library, send=True)
            for name, project in delivery["projects"].items():
                if project["errors"]:
                    print("Проверьте доставку в проект", name)
        for url, row in report.items():
            print(row["status"], url)
        if any(row["status"] in ("unavailable", "changed") for row in report.values()):
            raise SystemExit("Сверьте изменения и недоступные источники в .jebiga/method-watch/report.json.")


if __name__ == "__main__":
    main()
