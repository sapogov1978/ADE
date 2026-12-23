"""Проверить пакеты JEBIGA и собрать справочник источников из снимка репозитория."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from http.client import HTTPException
import json
from pathlib import Path
import sys
import tomllib
from urllib.parse import urlsplit
from urllib.request import Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/jebiga/scripts"))
sys.path.insert(0, str(ROOT / "components/interview/tools"))
import method_sources
import techniques
from policy import governance, practice

GUIDE = ROOT / "docs/method-sources.md"
CACHE = ROOT / ".jebiga/method-watch"
LIMIT = 16 * 1024 * 1024


def packages():
    folder = ROOT / "components/management_methods/methods/management"
    files = {p.name: p.read_text(encoding="utf-8") for p in folder.glob("*.methodology")}
    files.update({p.name: p.read_text(encoding="utf-8") for p in techniques.ROOT.glob("*.expertise")})
    library = practice.catalog(files)
    if len(library) != len(governance.catalog(files)) + len(techniques.catalog()):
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


def render(library):
    lines = ["# Источники методик JEBIGA", "",
             "Менеджер и аналитик сами выбирают методику. Здесь можно проверить, на какие материалы опирается команда. В каждом пакете приведены порядок действий, примеры и условия повторной проверки.", "",
             "Процедуры, ограничения и контрольные задания подготовлены для JEBIGA. Часть ссылок ведёт на карточку публикации или описание издателя. Для доступа к полному тексту может потребоваться подписка. Дата в таблице относится к редакции пакета.", "",
             "См. [как применять методику](../.agents/skills/jebiga/references/practices.md) и [как проверить изменения источников](development.md#проверка-источников-методик)."]
    for management, title in ((True, "Управление"), (False, "Интервью")):
        lines += ["", "## " + title, "", "| Пакет и дата проверки | Основной источник | Дополнительные материалы и их применение |",
                  "| --- | --- | --- |"]
        for name, row in sorted(library.items()):
            if ("family" in row) != management:
                continue
            link = (f"management_methods/methods/management/{name}.methodology" if management
                    else f"interview/methods/interview/analysis/{name}.expertise")
            refs = "<br>".join(f'[{r["focus"]}]({r["url"]})' for r in row["practice"]["references"])
            label = row.get("title", row.get("description"))
            lines.append(f'| [{label}](../components/{link}) · {row["checked"]} | '
                         f'[{urlsplit(row["source"]).hostname}]({row["source"]}) | {refs} |')
    return "\n".join(lines) + "\n"


def download(url):
    # Запускайте только для проверенного каталога разработчика. Запрос не содержит данных задачи.
    request = Request(practice.link(url), headers={"User-Agent": "JEBIGA/1.0 source-monitor"})
    with build_opener(method_sources.NoRedirect()).open(request, timeout=10) as response:
        raw = response.read(LIMIT + 1)
        if response.status != 200 or len(raw) > LIMIT:
            raise ValueError("Проверьте ответ сервера и размер документа.")
        if raw.startswith(b"%PDF-"):
            return sha256(raw).hexdigest()
        if response.headers.get_content_type() != "text/html":
            raise ValueError("Ожидается HTML или PDF.")
        return method_sources.fingerprint(raw.decode(response.headers.get_content_charset() or "utf-8",
                                                     errors="replace"), "")


def watch(library, folder, fetch=download):
    urls = {}
    for name, item in library.items():
        for url in [item["source"], *(r["url"] for r in item["practice"]["references"])]:
            urls.setdefault(url, []).append(name)
    folder.mkdir(parents=True, exist_ok=True)
    baseline = folder / "baseline.json"
    previous = json.loads(baseline.read_text(encoding="utf-8")) if baseline.exists() else {}

    def inspect(url):
        try:
            checksum = fetch(url)
        except (OSError, ValueError, HTTPException, LookupError) as error:
            return {"methods": urls[url], "status": "unavailable", "error": str(error)[:160]}
        status = "first" if url not in previous else "same" if previous[url] == checksum else "changed"
        return {"methods": urls[url], "status": status, "digest": checksum}

    with ThreadPoolExecutor(max_workers=5) as pool:
        report = dict(zip(urls, pool.map(inspect, urls)))
    for url, row in report.items():
        if row["status"] == "first":
            previous[url] = row["digest"]
    for path, data in ((baseline, previous), (folder / "report.json", report)):
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Обновить таблицу источников")
    parser.add_argument("--online", action="store_true", help="Сверить страницы из проверенного репозитория")
    args = parser.parse_args()
    library = packages()
    guide = render(library)
    if args.write:
        GUIDE.write_text(guide, encoding="utf-8")
    if GUIDE.read_text(encoding="utf-8") != guide:
        raise SystemExit("Сверьте источники и обновите справочник через --write.")
    print("Методик", len(library), "шагов", sum(len(v["practice"]["steps"]) for v in library.values()))
    if args.online:
        report = watch(library, CACHE)
        for url, row in report.items():
            print(row["status"], url)
        if any(row["status"] in ("unavailable", "changed") for row in report.values()):
            raise SystemExit("Сверьте изменения и недоступные источники в .jebiga/method-watch/report.json.")


if __name__ == "__main__":
    main()
