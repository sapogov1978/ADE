"""Подготовка, проверка и применение локальных редакций методик."""

from copy import deepcopy
from datetime import date
import json

import teams
from . import governance, monitor, practice
from .qualification import digest, text


def fields(item):
    """Менять можно содержание. Права, отбор, связи и адреса задаёт поставщик."""
    result = {"trial": (item, "trial")}
    for key in ("steps", "output", "revisit", "use", "avoid", "stop", "example"):
        if key in item and isinstance(item[key], str):
            result[key] = item, key
    for key in item.get("instructions", {}):
        result["instructions." + key] = item["instructions"], key
    data = item["practice"]
    for key, value in data.items():
        if key != "skill" and isinstance(value, str):
            result["practice." + key] = data, key
    for step in data["steps"]:
        for key in ("action", "output", "check"):
            result[f"steps.{step['id']}.{key}"] = step, key
    return result


def encode(value):
    if isinstance(value, dict):
        return "{ " + ", ".join(encode(k) + " = " + encode(v) for k, v in value.items()) + " }"
    if isinstance(value, list):
        return "[" + ", ".join(encode(v) for v in value) + "]"
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


def render(item):
    raw = "".join(f"{encode(k)} = {encode(v)}\n" for k, v in item.items())
    name = item["name"]
    suffix = ".methodology" if "family" in item else ".expertise"
    if practice.catalog({name + suffix: raw})[name] != item:
        raise ValueError("Проверьте сериализацию методики.")
    if suffix == ".methodology":
        governance.method(raw, name + suffix)
    return raw


def revise(item, changes, checked):
    new = deepcopy(item)
    allowed = fields(new)
    if not isinstance(changes, dict) or changes.keys() - allowed.keys():
        raise ValueError("Недопустимые поля редакции.")
    if not {"trial", "practice.pass"} <= changes.keys() or not any(k.startswith("steps.") for k in changes):
        raise ValueError("Обновите шаг процедуры, контрольное задание и критерий приёмки.")
    for path, value in changes.items():
        row, key = allowed[path]
        value = text(value, path)
        if len(value) > 4000 or value.casefold().split() == row[key].casefold().split():
            raise ValueError("Проверьте изменение поля " + path)
        row[key] = value
    base, patch = item["version"].rsplit(".", 1)
    new.update(version=base + "." + str(int(patch) + 1), checked=checked)
    render(new)
    return new


def propose(event, item, diff, data, actor):
    practice.exact(data, ("event", "action", "reason", "evidence", "changes"))
    if data["event"] != event or data["action"] not in ("editorial", "revise"):
        raise ValueError("Сверьте событие и вид изменения.")
    text(data["reason"], "reason")
    evidence = text(data["evidence"], "evidence")
    if diff and not any(evidence in line[1:] for line in diff.splitlines()[3:] if line.startswith(("+", "-"))):
        raise ValueError("Приведите точную цитату из изменённой строки.")
    new = None
    if data["action"] == "revise":
        new = revise(item, data["changes"], date.today().isoformat())
    elif data["changes"] != {}:
        raise ValueError("Редакторская правка не меняет процедуру.")
    draft = dict(proposal=data, author=actor, candidate=new)
    return dict(**draft, revision=digest(draft))


def check(draft, data):
    practice.exact(data, ("revision", "decision", "reason", "positive", "negative"))
    revision = digest({k: v for k, v in draft.items() if k != "revision"})
    if draft["revision"] != revision or data["revision"] != revision or data["decision"] not in ("approve", "reject"):
        raise ValueError("Проверьте редакцию и заключение.")
    for key in ("reason", "positive", "negative"):
        text(data[key], key)
    if data["positive"].strip().casefold() == data["negative"].strip().casefold():
        raise ValueError("Проверьте два разных случая.")


def guide(item, record):
    data = item["practice"]
    lines = [f"# {item.get('title', item.get('description'))} · {item['version']}", "",
             f"Проверено {item['checked']}. [Изменённый источник]({record['url']}).",
             "", record["draft"]["proposal"]["reason"], "", record["review"]["reason"], "",
             "## Как применять", "", data["principle"], "", data["terms"], "", data["inputs"],
             "", data["limits"], "", data["fallback"], "", data["technique"]]
    for step in data["steps"]:
        lines += ["", "### " + step["id"], "", step["action"], "", step["output"], "", step["check"]]
    lines += ["", "## Пример и исключение", "", data["example"], "", data["counterexample"],
              "", "## Контрольное задание", "", item["trial"], "", data["pass"], "", "## Основания", "",
              f"- [Основной источник]({item['source']})"]
    lines += [f"- [{r['focus']}]({r['url']})" for r in data["references"]]
    return "\n".join(" ".join(line.split()) for line in lines) + "\n"


def history(folder):
    records = monitor.read(folder, "decisions.json", [])
    for i, entry in enumerate(records):
        if (entry.get("previous") != (records[i - 1]["checksum"] if i else None)
                or entry.get("checksum") != digest({k: v for k, v in entry.items() if k != "checksum"})):
            raise ValueError(f"Проверьте запись {i + 1} в истории редакций.")
    return records


def append(folder, record):
    import runtime
    records = history(folder)
    record["previous"] = records[-1]["checksum"] if records else None
    runtime.save(folder / "decisions.json", [*records, dict(record, checksum=digest(record))])


def resolve(item, records):
    """Проход только по цепочке, которая продолжает точный снимок пакета."""
    accepted = {}
    base = digest(item)
    for record in records:
        if record["base"] != base or record["review"]["decision"] != "approve":
            continue
        draft = record["draft"]
        check(draft, record["review"])
        accepted[record["url"]] = record["after"]
        if draft["candidate"]:
            item = draft["candidate"]
            base = digest(item)
    return item, accepted


def apply(root, files):
    folder = teams.checked(root / "method-watch")
    records = history(folder)
    if not records:
        return
    library = practice.catalog(files)
    sources = "methods/interview/sources.json"
    anchors = json.loads(files[sources]) if sources in files else {}
    for path in list(files):
        if not path.endswith((".expertise", ".methodology")):
            continue
        name = path.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        if name not in library:
            continue
        original = library[name]
        item, accepted = resolve(original, records)
        if item != original:
            files[path] = render(item)
        if name in anchors and anchors[name]["url"] in accepted:
            anchors[name]["digest"] = accepted[anchors[name]["url"]]
            files[sources] = json.dumps(anchors, ensure_ascii=False, indent=2) + "\n"
