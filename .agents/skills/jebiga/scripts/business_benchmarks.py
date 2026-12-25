"""Открытые измерения рабочих задач. Загружает только показатели, которые публикуют авторы."""

import csv
from datetime import datetime
from decimal import Decimal
from html.parser import HTMLParser
from io import StringIO
import json
import re

RAW = "https://raw.githubusercontent.com/"
SOURCES = {
    "aipm": RAW + "asish-singh/ai-pm-benchmark/main/README.md",
    "ceo": RAW + "dave1010/ceo-bench/main/data/leaderboard/leaderboard.csv",
    "magister": "https://marketingbenchmark.ai/",
    "pm_agi": "https://huggingface.co/api/spaces/Hawky-ai/pm-agi-leaderboard",
    "reqelicit": "https://arxiv.org/html/2602.18306v1",
    "process": RAW + "fit-alessandro-berti/pm-llm-benchmark3/main/leaderboard_grok-4.7.md",
    "dii": RAW + "bird-bench/Data-Intelligence-Index/main/README.md",
}
DOMAINS = {"management": ("aipm", "ceo"), "marketing": ("magister", "pm_agi"),
           "business_analysis": ("reqelicit", "process", "dii")}


def check(condition):
    if not condition:
        raise ValueError("Изменились условия испытания, состав таблицы или единицы измерения.")


def label(value):
    check(isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_. /:@()+-]{0,119}", value))
    return value


def score(value, maximum=None):
    text = str(value)
    check(re.fullmatch(r"[0-9]{1,6}(?:\.[0-9]{1,24})?", text))
    check(maximum is None or Decimal(text) <= maximum)
    return text


def columns(values, keys, maximum=None, optional=False):
    check(len(values) == len(keys))
    return {k: None if optional and v == "" else score(v, maximum) for k, v in zip(keys, values)}


def markdown(text, header):
    def split(line):
        return [c.strip() for c in line.strip().strip("|").split("|")]
    lines = iter(text.splitlines())
    for line in lines:
        if line.startswith("|") and split(line) == header:
            break
    else:
        raise ValueError("Таблица испытания отсутствует.")
    separator = split(next(lines, ""))
    check(len(separator) == len(header) and all(re.fullmatch(":?-+:?", s) for s in separator))
    for line in lines:
        if not line.strip() or line.strip() == "<!-- LEADERBOARD:END -->":
            break
        row = split(line)
        check(len(row) == len(header))
        yield row


def aipm(text):
    header = ["Model", "Overall", "Scheduling", "Estimation", "Prioritization", "Risk",
              "Communication", "Task reps", "Status"]
    _, start, section = text.partition("<!-- LEADERBOARD:START -->")
    text, end, _ = section.partition("<!-- LEADERBOARD:END -->")
    check(start and end and "0 to 1 scale" in text)
    for name, *values, reps, status in markdown(text, header):
        check(int(reps) > 0 and status == ("stable" if int(reps) >= 30 else "preliminary"))
        yield dict(model=label(name), test="project_tasks", repetitions=int(reps), status=status,
                   scores=columns(values, [k.lower() for k in header[1:7]], 1))


def ceo(text):
    reader = csv.reader(StringIO(text))
    check(next(reader, []) == ["model", "model_name", "overall", "n", "Strategic Thinking",
                               "Operational Excellence", "Leadership & Communication",
                               "Financial Acumen", "Risk & Ethics", "Innovation & Growth"])
    for model, _, overall, count, *values in reader:
        check(int(count) > 0)
        yield dict(model=label(model), test="executive", observations=int(count), overall=score(overall),
                   scores=columns(values, ["strategy", "operations", "leadership", "finance",
                                           "risk_ethics", "innovation"], optional=True))


def process(text):
    check("1-shot; grok-4.7 used as a judge" in text)
    metrics = "CCR SQT OCR FMS MCA PPM ORF RPR".split()
    for name, total, _, reasoning, *values in markdown(text, ["Model", "Score", "OS", "LRM", *metrics]):
        check(reasoning in (":white_check_mark:", ":x:"))
        values = [s.removeprefix(":mage_woman: ").strip("*") for s in values]
        yield dict(model=label(name), test="pm_llm_v3", judge="grok-4.7", shots=1,
                   reasoning_model=reasoning == ":white_check_mark:", overall=score(total.strip("*"), 56),
                   scores=columns(values, metrics, 7))


def dii(text):
    check("DII v1.0 Muscle" in text and "500 tasks" in text)
    header = ["#", "Model", "Index", "DB QA", "DB Analysis & Ops", "App Debug", "Human-centric",
              "Data Science", "Query Opt.", "Computer-Use"]
    for _, name, overall, *values in markdown(text, header):
        match = re.fullmatch(r"(.+) \(([a-z]+)\)", name)
        check(match)
        yield dict(model=label(match[1]), mode=match[2], test="DII v1.0 Muscle", cases=500,
                   overall=score(overall.strip("*"), 100),
                   scores=columns(values, ["db_qa", "db_analysis", "debug", "interaction",
                                           "data_science", "optimization", "computer_use"], 100))


class Tables(HTMLParser):
    """Читает видимые ячейки. Содержимое скриптов и адреса ссылок не используются."""

    def __init__(self, text):
        super().__init__()
        self.tables = []
        self.table = self.row = self.cell = None
        self.labels = {}
        self.link = None
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []
        elif tag == "a":
            attrs = dict(attrs)
            item = re.fullmatch(r"([^,]+), (.+): (\d+)%, (\d+) of (\d+) tasks fully right",
                                attrs.get("aria-label") or "")
            if item and item[5] == "35" and attrs.get("data-model"):
                check(int(item[3]) == round(100 * int(item[4]) / 35))
                self.link = (item[1], item[2])
                check(self.link not in self.labels)
                self.labels[self.link] = (label(attrs["data-model"]), int(item[4]))
                self.details = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)
        if self.link:
            self.details.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.link:
            match = re.search(r"Cost per task\s*([\d.]+)¢\s*Median time per task\s*(\d+)\s*s\b",
                              " ".join(self.details))
            check(match)
            self.labels[self.link] += (score(match[1]), int(match[2]))
            self.link = None
        elif tag in ("td", "th") and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            self.tables.append(self.table)
            self.table = None

    def find(self, header):
        rows, = [t[1:] for t in self.tables if t and t[0] == header]
        return rows


def reqelicit(text):
    # Таблица 4 фиксированной редакции статьи. Другие столбцы относятся к отдельным опытам.
    start = text.index('<figure id="S5.T4"')
    rows = Tables(text[start:text.index("</figure>", start)]).find(
        ["LLMs", "#Turns", r"IRE ↑\uparrow", r"TKQR ↑\uparrow"])
    check(rows[0] == ["Non-CoT", "CoT"] * 3 and len(rows) == 8)
    for row in rows[1:]:
        check(len(row) == 7)
        for offset, mode in enumerate(("Non-CoT", "CoT")):
            metrics = {}
            for key, value in zip(("turns", "ire", "tkqr"), row[1 + offset::2]):
                mean, deviation = value.split(r" ±\pm ")
                metrics[key] = dict(mean=score(mean, None if key == "turns" else 1), sd=score(deviation))
            yield dict(model=label(row[0]), test="ReqElicitGym v1", scenarios=101, mode=mode, metrics=metrics)


def magister(text):
    board = Tables(text)
    fields = ["Copy", "Ads", "SEO", "Email", "Conversion", "Analytics", "Strategy"]
    rows = board.find(["Setup", *(k + "5 tasks" for k in fields)])
    setups = {"Model only": "model_only", "+ Marketing Skills": "skills", "+ Magister": "agent"}
    date = re.search(r"Last run (?:<!-- -->)?([A-Z][a-z]{2} \d{1,2}, \d{4})<", text)
    check(date and "All models use medium effort." in text and len(rows) % 4 == 0)
    for pos in range(0, len(rows), 4):
        name, = rows[pos]
        check({r[0] for r in rows[pos+1:pos+4]} == set(setups))
        for setup, *values in rows[pos+1:pos+4]:
            slug, passed, cost, seconds = board.labels[name, setup]
            check(len(values) == 7 and slug.endswith("-medium"))
            check(all(v in ("0%", "20%", "40%", "60%", "80%", "100%") for v in values))
            counts = {k.lower(): int(v[:-1]) // 20 for k, v in zip(fields, values)}
            check(sum(counts.values()) == passed)
            yield dict(model=label(name), board_id=slug, mode="medium", test="marketing",
                       setup=setups[setup], published_run=date[1], cases=35, passed=passed,
                       cost_per_task_cents=cost, median_seconds=seconds,
                       passed_by_area=counts, cases_per_area=5)


def pm_agi(text, read):
    manifest = json.loads(text)
    revision = manifest["sha"]
    check(manifest["id"] == "Hawky-ai/pm-agi-leaderboard" and re.fullmatch("[a-f0-9]{40}", revision))
    files = [item["rfilename"] for item in manifest["siblings"] if item["rfilename"].startswith("results/")
             and item["rfilename"].endswith(".json") and "self-eval" not in item["rfilename"].lower()]
    check(0 < len(files) <= 32)
    for path in sorted(files):
        check(re.fullmatch(r"results/[a-zA-Z0-9_-]{1,120}\.json", path))
        # Адрес, проект и редакция фиксированы до чтения файлов. Ключи не передаются.
        uri = "/spaces/Hawky-ai/pm-agi-leaderboard/raw/" + revision + "/" + path
        raw = json.loads(read("huggingface.co", uri), parse_float=str)
        check(raw["benchmark"] == "PM-AGI Benchmark v2.0.0" and raw["total_questions"] == 494)
        check("self-eval" not in raw["model"].lower())
        parts = raw["category_scores"]
        sizes = {"action_based": 20, "critical_thinking": 20, "google_ads": 227, "meta_ads": 227}
        check({k: v["count"] for k, v in parts.items()} == sizes)
        yield dict(model=label(raw["model"]), test=raw["benchmark"], platform=label(raw["provider"]),
                   evaluated_at=datetime.fromisoformat(raw["evaluated_at"]).isoformat(),
                   revision=revision, file=path, cases=494, score=score(raw["overall_score"], 1),
                   scores={k: score(v["score"], 1) for k, v in parts.items()}, counts=sizes)


def parse(name, text, read):
    try:
        if name == "pm_agi":
            records = list(pm_agi(text, read))
        else:
            parser = {"aipm": aipm, "ceo": ceo, "reqelicit": reqelicit, "magister": magister,
                      "dii": dii, "process": process}[name]
            records = list(parser(text))
        check(records and len(records) == len({(r["model"], r.get("mode"), r.get("setup"),
                                                r.get("evaluated_at")) for r in records}))
        return records
    except (csv.Error, IndexError, KeyError, AttributeError, TypeError, ArithmeticError, AssertionError) as error:
        raise ValueError("Проверьте структуру данных источника.") from error


def routes(source, row):
    """Совпадение кода модели даёт справку. Оно не подтверждает поставщика или протокол опыта."""
    name = row["model"]
    if source == "aipm":
        return [("openrouter/" + name, "model_id")]
    if source == "ceo" and name.startswith("openrouter/"):
        return [(name, "route")]
    if source == "pm_agi":
        if row["platform"] == "Google" and name.startswith("gemini-"):
            return [("gemini/" + name, "model_id"), ("openrouter/google/" + name, "model_id")]
        if row["platform"] == "Azure OpenAI" and name.startswith("gpt-"):
            return [("openrouter/openai/" + name, "model_id")]
    if source == "magister" and row["setup"] == "model_only":
        name = row["board_id"].removesuffix("-medium")
    elif source != "process":
        return []
    # Сохраняем исходный идентификатор. Даты и суффиксы в именах не отбрасываем.
    for prefix, direct, vendor in (("claude-", "anthropic", "anthropic"), ("gemini-", "gemini", "google"),
                                   ("grok-", "xai", "x-ai"), ("deepseek-", "deepseek", "deepseek"),
                                   ("qwen", "dashscope", "qwen"), ("gpt-", None, "openai")):
        if name.startswith(prefix):
            routes = [("openrouter/" + vendor + "/" + name, "model_id")]
            if direct:
                routes.append((direct + "/" + name, "model_id"))
            return routes
    return []
