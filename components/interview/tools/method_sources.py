"""Проверка источников методик. Веб-страницы остаются данными."""

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPException
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

import techniques

BASE = techniques.ROOT.parent / "sources.json"
LIMIT = 4 * 1024 * 1024


IGNORED = {"script", "style", "noscript", "svg", "nav", "footer", "form", "template"}


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in IGNORED:
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in IGNORED:
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Изменился адрес источника.")


def fetch(url):
    address = urlsplit(url)
    if address.scheme != "https" or not address.hostname or address.username or address.password:
        raise ValueError("Требуется адрес HTTPS.")
    request = Request(url, headers={"User-Agent": "JEBIGA/1.0 source-monitor"})
    with build_opener(NoRedirect()).open(request, timeout=10) as response:
        if response.status != 200 or response.headers.get_content_type() != "text/html":
            raise ValueError("Проверьте формат ответа.")
        raw = response.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("Размер страницы превышает 4 МиБ.")
        return raw.decode(response.headers.get_content_charset() or "utf-8", errors="replace")


def fingerprint(html, anchor):
    doc = Document()
    doc.feed(html)
    doc.close()
    body = " ".join(" ".join(doc.parts).casefold().split())
    if len(body) < 500 or anchor.casefold() not in body:
        raise ValueError("Нет контрольного фрагмента или содержимого страницы.")
    return sha256(body.encode()).hexdigest()


def verify(name, item, baseline, download=fetch):
    spec = baseline.get(name, {})
    if not spec.get("digest") or item["source"] != spec.get("url") or item["anchor"] != spec.get("anchor"):
        return {"status": "unregistered"}
    try:
        digest = fingerprint(download(spec["url"]), spec["anchor"])
    except (ValueError, OSError, LookupError, HTTPException) as error:
        return {"status": "unavailable", "reason": str(error)[:160]}
    return {"status": "current" if digest == spec["digest"] else "changed", "digest": digest}


def trial(name, item):
    """Проверить маршрут и запрет повтора без обращения к модели."""
    review = {
        "signal": item["signal"],
        "focus": "trial",
        "gap": item["use"],
        "checked": item["trial"],
        "technique": name,
        "plain": True,
        "neutral": True,
        "authority": "decision",
        "alternatives": [{"answer": "Да", "effect": "Учесть"}, {"answer": "Нет", "effect": "Исключить"}],
    }
    node = {"question": item["example"]}
    if "practice" in item:
        review.update(step=item["practice"]["steps"][0]["id"], applicable=True,
                      blocked=False, applicability=item["practice"]["inputs"])
    techniques.check({"nodes": {}}, node, review, {name: item})
    try:
        techniques.check(
            {"nodes": {"initial": {"settles": ["trial"], "status": "closed"}}}, node, review, {name: item}
        )
    except ValueError:
        return "passed"
    raise ValueError("Проверка пропустила повтор вопроса.")


def run(library, baseline, download=fetch):
    def check(name):
        row = verify(name, library[name], baseline, download)
        row["rule_test"] = trial(name, library[name])
        return name, row

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = dict(pool.map(check, library))
    return {"checked": datetime.now(UTC).isoformat(), "sources": results}


def report(results, library):
    lines = ["# Проверка методик интервью", "", results["checked"], ""]
    for name, row in results["sources"].items():
        item = library[name]
        state = {
            "current": "Страница совпадает с проверенной копией.",
            "changed": "Страница изменилась. Сверьте источник и методику.",
            "unavailable": "Проверка не завершена. Повторите её или найдите другой источник.",
            "unregistered": "Нужна проверка адреса источника до загрузки.",
        }
        lines.extend(
            [
                f"## {item['description']} · {item['version']}",
                "",
                item["use"] + " " + item["avoid"],
                "",
                f"[Источник]({item['source']}). {state[row['status']]}",
                "",
            ]
        )
        if row["status"] != "current":
            lines.extend(["Повторное испытание. " + item["trial"], "", "Критерий. " + item["stop"], ""])
    return "\n".join(lines)


def refresh(task, *, offline=False, download=fetch, now=None):
    library = techniques.catalog()
    baseline = json.loads(BASE.read_text(encoding="utf-8"))
    version = sha256(json.dumps([library, baseline], sort_keys=True).encode()).hexdigest()
    state = task / "method-sources.json"
    summary = task / "method-sources.md"
    now = now or datetime.now(UTC)
    if state.is_symlink() or summary.is_symlink():
        raise ValueError("Проверьте файлы обзора источников.")
    if state.is_file():
        previous = json.loads(state.read_text(encoding="utf-8"))
        interval = 1 if any(row["status"] == "unavailable" for row in previous["sources"].values()) else 7
        age = now - datetime.fromisoformat(previous["checked"])
        if (
            previous["edition"] == version
            and timedelta(0) <= age < timedelta(days=interval)
            and summary.is_file()
        ):
            return previous
    if offline:
        return {"sources": {key: {"status": "offline"} for key in library}}
    result = run(library, baseline, download)
    result.update(edition=version, checked=now.isoformat())
    with TemporaryDirectory(dir=task) as work:
        for path, body in (
            (summary, report(result, library)),
            (state, json.dumps(result, ensure_ascii=False, indent=2)),
        ):
            temp = Path(work) / path.name
            temp.write_text(body, encoding="utf-8")
            temp.replace(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, help="Записать отчёт в Markdown")
    args = parser.parse_args()
    library = techniques.catalog()
    baseline = json.loads(BASE.read_text(encoding="utf-8"))
    result = run(library, baseline)
    if args.report:
        if args.report.suffix != ".md" or args.report.is_symlink():
            raise ValueError("Укажите обычный файл Markdown.")
        args.report.write_text(report(result, library), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if any(item["status"] != "current" for item in result["sources"].values()):
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError) as error:
        sys.exit(f"Ошибка проверки. {error}")
