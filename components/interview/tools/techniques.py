"""Выбор методики и проверка основания для одного вопроса."""

import re
import tomllib
from pathlib import Path

ROLE = "jebiga_business_analyst"
NAME = re.compile(r"[a-z][a-z0-9_]*")
FOCUS = re.compile(r"[a-z][a-z0-9_.-]{0,95}")
ROOT = Path(__file__).resolve().parents[1] / "methods/interview/analysis"


def text(row, field):
    value = row.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Заполните {field}.")
    return value.strip()


def read(file, raw):
    data = tomllib.loads(raw.decode("utf-8"))
    for key in ("name", "signal", "description", "use", "avoid", "stop", "example", "trial", "source", "anchor"):
        text(data, key)
    if (
        data["name"] != file.stem
        or not NAME.fullmatch(file.stem)
        or not NAME.fullmatch(data["signal"])
        or not data["source"].startswith("https://")
        or not re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", text(data, "version"))
        or not isinstance(data.get("instructions"), dict)
    ):
        raise ValueError(f"Проверьте методику {file.name}.")
    text(data["instructions"], ROLE)
    if int(data["version"].split(".")[0]) >= 2:
        package = data.get("practice")
        if not isinstance(package, dict) or not package.get("steps"):
            raise ValueError("Заполните процедуру методики.")
        for step in package["steps"]:
            for key in ("id", "action", "output", "check"):
                text(step, key)
    return data


def catalog(folder=ROOT):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Нет каталога методик интервью.")
    result = {}
    for file in sorted(folder.glob("*.expertise")):
        if file.is_symlink():
            raise ValueError("Проверьте путь к методике.")
        result[file.stem] = read(file, file.read_bytes())
    if not result:
        raise ValueError("Пустой каталог методик.")
    return result


def recommend(library, signals):
    if not isinstance(signals, list) or not all(isinstance(k, str) for k in signals):
        raise ValueError("Укажите список signals.")
    result = {}
    for signal in signals:
        matches = [name for name, spec in library.items() if spec["signal"] == signal]
        if not matches:
            raise ValueError(f"Нет методики для {signal}. Проверьте каталог или запросите помощь.")
        result[signal] = matches
    return result


def focus_keys(keys):
    if not isinstance(keys, list) or any(not isinstance(k, str) or not FOCUS.fullmatch(k) for k in keys):
        raise ValueError("Проверьте ключи решений в settles.")
    return sorted(set(keys))


def known(graph):
    index = {}
    for key, node in graph["nodes"].items():
        if node["status"] == "closed":
            for focus in node.get("settles", []):
                index.setdefault(focus, []).append(key)
    return index


def words(value):
    return re.findall(r"\w+", value.casefold().replace("ё", "е"))


def check(graph, node, review, library):
    if not isinstance(review, dict) or not review:
        raise ValueError("Перед вопросом заполните review.")
    focus = text(review, "focus")
    focus_keys([focus])
    covered = known(graph).get(focus)
    if covered:
        raise ValueError("Ответ уже есть в " + ", ".join(covered) + ". Проверьте новое условие.")
    signal = text(review, "signal")
    matches = recommend(library, [signal])[signal]
    chosen = review.get("technique", matches[0] if len(matches) == 1 else None)
    if chosen not in matches:
        raise ValueError("Выберите совместимую методику — " + ", ".join(matches))
    procedure = {}
    if "practice" in library[chosen]:
        if review.get("applicable") is not True or review.get("blocked") is not False:
            raise ValueError("Подтвердите условия применения и проверьте ограничения методики.")
        step = text(review, "step")
        if step not in {s["id"] for s in library[chosen]["practice"]["steps"]}:
            raise ValueError("Укажите шаг выбранной методики.")
        procedure = dict(step=step, applicability=text(review, "applicability"),
                         applicable=True, blocked=False, work=review.get("work", "DISCOVERY"))
    if review.get("authority") not in ("intent", "experience", "preference", "decision"):
        raise ValueError("Уточните полномочия. Профессиональную оценку передайте специалисту.")
    if review.get("neutral") is not True or review.get("plain") is not True:
        raise ValueError("Проверьте нейтральность и понятность вопроса.")
    if len(re.findall(r"[?？؟]+", node["question"])) > 1:
        raise ValueError("Оставьте один вопрос.")
    options = review.get("alternatives")
    if not isinstance(options, list) or len(options) < 2 or not all(isinstance(o, dict) for o in options):
        raise ValueError("Укажите два возможных ответа и их последствия.")
    for key in ("answer", "effect"):
        variants = [tuple(words(text(o, key))) for o in options]
        if not all(variants) or len(set(variants)) != len(variants):
            raise ValueError("Сравните разные ответы и разные последствия для решения.")
    return {
        **procedure,
        "focus": focus,
        "signal": signal,
        "technique": chosen,
        "version": library[chosen]["version"],
        "gap": text(review, "gap"),
        "checked": text(review, "checked"),
        "authority": review["authority"],
        "neutral": True,
        "plain": True,
        "alternatives": options,
    }
