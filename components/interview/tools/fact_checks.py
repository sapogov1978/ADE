"""Проверка источников и основания решений в документе заказчика."""

from datetime import date
import hashlib
import html
import re
from urllib.parse import urlsplit


def field(data, name):
    value = data.get(name)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Заполните поле {name}.")
    return value.strip()


def classify(change, nodes, refs):
    kind = field(change, "kind")
    if kind not in ("intent", "assumption", "claim"):
        raise ValueError("Укажите вид основания — intent, assumption или claim.")
    if kind == "claim" and change["sufficient"]:
        raise ValueError("Для проверяемого утверждения укажите sufficient=false.")
    if kind != "claim" and not change["sufficient"]:
        raise ValueError("Выделите проверяемое утверждение в отдельную область claim.")
    if kind == "intent" and any(nodes[k]["source"] != "customer" for k in refs):
        raise ValueError("Для замысла укажите ответ заказчика.")
    result = {"kind": kind}
    if kind != "intent":
        result["statement"] = field(change, "statement")
    if kind == "assumption":
        result["limits"] = field(change, "limits")
    return result


def local_digest(task, link, *, report=False):
    if task is None or not (report or link.startswith(("evidence/", "team/methods/"))):
        raise ValueError("Поместите копию источника в evidence/ внутри задачи.")
    path = task
    for part in link.split("/"):
        if not re.fullmatch(r"[\w-][\w.-]*", part):
            raise ValueError("Проверьте относительный путь к источнику.")
        path = path / part
        if path.is_symlink():
            raise ValueError("Не используйте символьную ссылку на источник.")
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Нет содержимого источника {link}.")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def source(item, task):
    if not isinstance(item, dict):
        raise ValueError("Опишите источник и его связь с выводом.")
    data = {k: field(item, k) for k in ("title", "link", "locator", "checked", "evidence")}
    if "version" in item:
        data["version"] = field(item, "version")
    checked = date.fromisoformat(data["checked"])
    if checked.isoformat() != data["checked"] or checked > date.today():
        raise ValueError("Укажите дату проверки источника в формате YYYY-MM-DD.")
    link = data["link"]
    if re.search(r'[\s\x00-\x1f<>\\]', link):
        raise ValueError("Проверьте ссылку на источник.")
    address = urlsplit(link)
    if address.scheme:
        if address.scheme not in ("http", "https") or not address.hostname or address.username is not None:
            raise ValueError("Укажите ссылку HTTP или HTTPS без данных доступа.")
    else:
        data["sha256"] = local_digest(task, link)
    return data


def evidence(change, task):
    verdict = field(change, "verdict")
    if verdict not in ("confirmed", "refuted", "conflict", "inconclusive"):
        raise ValueError("Проверьте результат исследования в verdict.")
    sources = change.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("Приложите проверенные источники к заключению.")
    return dict(verdict=verdict, finding=field(change, "finding"), effect=field(change, "effect"),
                sources=[source(s, task) for s in sources])


def attachments(graph):
    result = {}
    for report in graph.get("research", []):
        for s in report["sources"]:
            if "sha256" in s and result.setdefault(s["link"], s["sha256"]) != s["sha256"]:
                raise ValueError("Для другой редакции источника используйте новое имя файла.")
    return result


def changed_files(graph, task):
    changed = []
    for link, digest in attachments(graph).items():
        try:
            if local_digest(task, link) == digest:
                continue
        except (OSError, ValueError):
            pass
        changed.append(link)
    return changed


LABELS = dict(heading="Основания решений", intent="Решение заказчика", assumption="Предположение",
              confirmed="Подтверждено", refuted="Опровергнуто", conflict="Обнаружено противоречие",
              inconclusive="Данных недостаточно", effect="Влияние на решение", reply="После уточнения",
              methods="Методики", checked="Проверено", previous="Предыдущая проверка")


def plain(text):
    return re.sub(r"([\\`*_\[\]])", r"\\\1", html.escape(" ".join(text.split()), quote=False))


def citation(item):
    return f'[{plain(item["title"])}](<{item["link"]}>)'


def inline(text, graph):
    def replace(match):
        key = match.group(1)
        domain = graph["domains"].get(key)
        if not domain or domain["status"] != "reviewed":
            raise ValueError(f"Нет актуального заключения для ссылки {key}.")
        report = graph["research"][domain["report"]["entry"] - 1]
        return " · ".join(citation(s) for s in report["sources"])

    return re.sub(r"\[\[([A-Za-z][A-Za-z0-9_-]*)\]\]", replace, text)


def render(graph, draft, localized):
    labels = draft.get("labels", {}) if localized else LABELS
    if not isinstance(labels, dict):
        raise ValueError("Укажите названия разделов документа в labels.")

    def label(name):
        return plain(field(labels, name))

    lines = ["## " + label("heading")]
    for domain in graph["domains"].values():
        kind = domain["kind"]
        if kind == "claim":
            continue
        text = domain["basis"] if kind == "intent" else domain["statement"] + " " + domain["limits"]
        lines.append(f'**{label(kind)} · {plain(domain["topic"])}** — {plain(text)}')
    for report in graph.get("research", []):
        domain = graph["domains"][report["domain"]]
        heading = label(report["verdict"])
        if domain.get("report", {}).get("entry") != report["entry"]:
            heading = label("previous") + " · " + heading
        lines.append(f'### {heading} · {plain(report["topic"])}')
        lines.append(plain(report["statement"]))
        lines.append(plain(report["finding"]))
        citations = []
        for source in report["sources"]:
            version = " · " + plain(source["version"]) if "version" in source else ""
            citations.append(f'- {citation(source)} · {plain(source["locator"])}'
                             f'{version} · {label("checked")} {source["checked"]} — {plain(source["evidence"])}')
        lines.append("\n".join(citations))
        lines.append(f'**{label("effect")}** — {plain(report["effect"])}')
        if report.get("resolution"):
            lines.append(f'**{label("reply")}** — {plain(report["resolution"])}')
    methods = ["interview.md", "domains.md"]
    if graph.get("research"):
        methods.append("fact_checking.md")
    methods.extend(f"profiles/{p}.json" for p in graph["profiles"] if p != "core")
    lines.append("**" + label("methods") + "** · " + " · ".join(
        f"[{name}](team/methods/interview/{name})" for name in methods))
    return "\n\n".join(lines)
