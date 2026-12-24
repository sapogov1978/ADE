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


def evidence(change, task, domain, grant, record):
    """Содержание заключения берём только из реестра. Интервью добавляет вопросы."""
    if change.keys() - {"op", "id", "revision", "fact_ref", "questions", "followup", "no_gaps"}:
        raise ValueError("Вместо текста и решения исполнителя укажите fact_ref из реестра.")
    claim = record["claim"]
    actor = record.get("author", {})
    if (record["ref"] != change["fact_ref"] or claim["decision"] != domain["decision"]
            or claim["statement"] != domain["statement"] or actor.get("work") != "CHECK_FACTS"
            or actor.get("agent") != grant["agent"] or actor.get("grant") != grant["admission"]):
        raise ValueError("Заключение относится к другому утверждению или допуску.")
    report = record["report"]
    verdict = report["verdict"]
    if verdict in ("confirmed", "refuted"):
        if not record["current"] or record["status"] != "resolved":
            raise ValueError("Заключение требует проверки или утратило силу.")
    elif verdict not in ("conflict", "inconclusive") or record["status"] != verdict:
        raise ValueError("Проверьте статус исследования.")
    sources = []
    for src in report["sources"]:
        item = source(dict(src, evidence=src["quote"]), task)
        if task is not None and local_digest(task, src["snapshot"]) != src["sha256"]:
            raise ValueError("Изменилась копия источника.")
        item.update(snapshot=src["snapshot"], sha256=src["sha256"], reason=src["reason"],
                    valid_until=src["valid_until"])
        sources.append(item)
    return dict(verdict=verdict, finding=report["finding"], effect=report["effect"], sources=sources,
                fact_ref=record["ref"], confidence=report["confidence"], grounds=report["grounds"],
                limits=report["limits"], method=claim["method"], scope=claim["scope"])


def active(graph):
    for report in graph.get("research", []):
        if "entry" not in report or graph["domains"][report["domain"]].get("report", {}).get("entry") == report["entry"]:
            yield report


def references(graph):
    return [field(r, "fact_ref") for r in active(graph) if r["verdict"] in ("confirmed", "refuted")]


def attachments(graph):
    result = {}
    for report in active(graph):
        for s in report["sources"]:
            if "sha256" in s and result.setdefault(s.get("snapshot", s["link"]), s["sha256"]) != s["sha256"]:
                raise ValueError("Для другой редакции источника используйте новое имя файла.")
    return result


def changed_files(graph, task):
    changed = []
    if task is None:
        return changed
    for link, digest in attachments(graph).items():
        try:
            if local_digest(task, link) == digest:
                continue
        except (OSError, ValueError):
            pass
        changed.append(link)
    return changed


LABELS = dict(heading="Основания решений", intent="Решение заказчика", assumption="Предположение",
              confidence="Уверенность", limits="Ограничения", scope="Область проверки",
              very_low="очень низкая", low="низкая", medium="средняя", high="высокая", very_high="очень высокая",
              confirmed="Подтверждено", refuted="Опровергнуто", conflict="Обнаружено противоречие",
              inconclusive="Данных недостаточно", effect="Влияние на решение", reply="После уточнения",
              methods="Методики", checked="Проверено", until="Перепроверить после", previous="Предыдущая проверка")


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
        if "fact_ref" in report:
            lines.append(f'{label("scope")} — {plain(report["scope"])}. '
                         f'[{plain(report["method"])}](team/methods/facts/{report["method"]}.methodology)')
            lines.append(f'{label("confidence")} — {label(report["confidence"])}. {plain(report["grounds"])}')
            lines.append(f'{label("limits")} — {plain(report["limits"])}')
        citations = []
        for source in report["sources"]:
            version = " · " + plain(source["version"]) if "version" in source else ""
            note = ""
            if "reason" in source:
                note = f' {plain(source["reason"])} {label("until")} {source["valid_until"]}.'
            citations.append(f'- {citation(source)} · {plain(source["locator"])}'
                             f'{version} · {label("checked")} {source["checked"]} — «{plain(source["evidence"])}».{note}')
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
