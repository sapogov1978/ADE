"""Очередь сравнений. Предварительные сведения не дают допуска к работе."""

from decimal import Decimal, InvalidOperation
from fractions import Fraction
import re

from . import metering, workplan
from .budget import amount, display
from .qualification import text


def scores(names, prefix="scores"):
    return {prefix + "." + name for name in names.split()}


# Разрешены показатели качества. Номер редакции, цена и размер выборки не означают качество.
METRICS = {
    "aipm": scores("overall scheduling estimation prioritization risk communication"),
    "ceo": {"overall"} | scores("strategy operations leadership finance risk_ethics innovation"),
    "magister": {"passed"} | scores("copy ads seo email conversion analytics strategy", "passed_by_area"),
    "pm_agi": {"score"} | scores("action_based critical_thinking google_ads meta_ads"),
    "process": {"overall"} | scores("CCR SQT OCR FMS MCA PPM ORF RPR"),
    "dii": {"overall"} | scores("db_qa db_analysis debug interaction data_science optimization computer_use"),
    "reqelicit": {"metrics.ire.mean", "metrics.tkqr.mean"},
    "vectara": {"consistency_pct", "answered_pct", "hallucination_pct"},
    "finbench": {"avg_score"},
    "aider": {"passed"},
}


def validate(data, required):
    if "signal" in data:
        signal = data["signal"]
        metering.fields(signal, ("skill", "source", "metric", "reason"), ("test",))
        for k, v in signal.items():
            text(v, k)
        if signal["skill"] not in required:
            raise ValueError("Укажите обязательное умение из профиля работы.")
        if signal["metric"] not in METRICS.get(signal["source"], set()):
            raise ValueError("Проверьте показатель качества и источник.")
        if signal["source"] == "finbench" and "test" not in signal:
            raise ValueError("Укажите таблицу FinBench в поле test.")
    if "matches" in data:
        source = data.get("signal", {}).get("source")
        if source not in ("dii", "reqelicit", "finbench"):
            raise ValueError("Ручное сопоставление допустимо только для таблиц без маршрутов.")
        matches = data["matches"]
        metering.fields(matches, ("digest", "profiles"), ("condition",))
        checksum = re.compile("[a-f0-9]{64}")
        text(matches["digest"], "digest", checksum)
        if source == "reqelicit":
            if matches.get("condition") not in ("CoT", "Non-CoT"):
                raise ValueError("Для интервью укажите единое условие CoT или Non-CoT.")
        elif "condition" in matches:
            raise ValueError("Поле condition относится только к ReqElicitGym.")
        if not isinstance(matches["profiles"], dict) or not matches["profiles"]:
            raise ValueError("Нет сопоставлений профилей.")
        for key, match in matches["profiles"].items():
            text(key, "config", checksum)
            metering.fields(match, ("model", "reason"))
            text(match["model"], "model")
            text(match["reason"], "reason")
    if "probe_tokens" in data:
        tokens = data["probe_tokens"]
        metering.fields(tokens, metering.UNITS)
        if any(type(n) is not int or not 0 <= n <= 10**9 for n in tokens.values()) or not sum(tokens.values()):
            raise ValueError("Проверьте прогноз расхода токенов на один вызов.")


def linked(data, source, info):
    """Служба указывает обозначение, программа извлекает саму оценку из проверенной таблицы."""
    matches = data["matches"]
    link = matches["profiles"].get(info["config"])
    if not link or not source or source["digest"] != matches["digest"]:
        return []
    name = data["signal"]["source"]
    rows = []
    for row in source["rows"]:
        if row["model"] != link["model"]:
            continue
        if name == "reqelicit" and row["mode"] != matches["condition"]:
            continue
        if name == "dii" and row["mode"] != info["reasoning"]:
            continue
        item = dict(row, basis="reviewed_label", source=name, checked_at=source["checked_at"],
                    reason=link["reason"], digest=source["digest"])
        if name == "reqelicit":
            item["condition"] = item.pop("mode")
        rows.append(item)
    return rows


def public(profile, signal):
    if not signal:
        return None, "Показатель для этого умения не задан."
    if signal["source"] in profile.get("failed_sources", []):
        return None, "Последнее обновление источника не удалось."
    values = []
    for row in profile.get("public_evidence", []):
        if (row["source"] != signal["source"] or row.get("basis") not in ("route", "model_id", "reviewed_label")
                or signal.get("test", row.get("test")) != row.get("test")
                or row.get("mode") not in (None, profile.get("reasoning", "default"))
                or row.get("setup", "model_only") != "model_only"):
            continue
        value = row
        for part in signal["metric"].split("."):
            value = value.get(part) if isinstance(value, dict) else None
        try:
            score = Decimal(str(value))
            if not score.is_finite() or score < 0:
                continue
        except InvalidOperation:
            continue
        detail = {k: row[k] for k in ("test", "checked_at", "basis", "model", "reason", "digest", "condition",
                                      "mode", "cases", "observations",
                                      "repetitions", "status", "published_run", "version", "format") if k in row}
        detail["value"] = str(score)
        if row["source"] == "aider":
            if not row.get("cases"):
                continue
            score = Fraction(score) / row["cases"]
        if signal["metric"] == "hallucination_pct":
            score = -score
        values.append((score, detail))
    if len(values) != 1:
        return None, "Нет однозначного измерения для модели, показателя и режима."
    return values[0]


def local(groups, info):
    # Полный отпечаток учитывает роль, профиль, редакцию методик, критерии и условия пробы.
    matches = [g for g in groups if g["purpose"] == "benchmark" and g["role"] == info["role"]
               and g["series"] == info["fingerprint"] and g["profile"] == info["config"]
               and g["reasoning"] == info["reasoning"] and not g["expired"] and g["count"]]
    if len(matches) != 1:
        return None
    row = matches[0]
    return {k: row[k] for k in ("count", "passed", "critical_errors", "mean_ms", "peak_ms", "last")}


def priority(item, score, job, objective):
    history = item.get("history")
    speed = history["mean_ms"] if history else None
    cost = amount(item["estimate"]) if "estimate" in item else None

    def ascending(n):
        return n is None, n or 0

    if history:
        rate = Fraction(history["passed"], history["count"])
        failed = (history["critical_errors"] or 100 * rate < job["min_score"] or
                  (job["risk"] == "critical" and rate < 1) or
                  (job.get("max_ms") and history["peak_ms"] is not None and history["peak_ms"] > job["max_ms"]))
        quality = (3 if failed else 0, -rate)
    else:
        quality = (1, -score) if score is not None else (2, 0)
    keys = {"quality": quality, "cost": ascending(cost), "time": ascending(speed)}
    order = [objective] + [k for k in keys if k != objective]
    return (quality[0] == 3, *(keys[k] for k in order), item["agent"])


def build(work, report, profiles, groups, events, plan, selected, *, conflict=False, sources=None, errors=None):
    """Предлагает первые пробы с учётом требуемого числа моделей и поставщиков."""
    job = plan["jobs"][work]
    suite = workplan.latest(events, "suite", work)
    if not suite:
        return
    data = suite["suite"]
    signal = data.get("signal")
    models, providers, waiting, pending = set(), set(), [], []
    for agent, row in {**report["candidates"], **report["excluded"]}.items():
        info = row.get("comparison", {})
        if "score" in info:
            models.add((info["provider"], info["model"]))
            providers.add(info["provider"])
        if info.get("next") == "grade":
            waiting.append(agent)
        if info.get("next") != "benchmark":
            continue
        profile = profiles.get(info["runtime"], {})
        item = dict(agent=agent, **{k: info[k] for k in ("provider", "model", "role", "reasoning", "runtime")})
        item["calls"] = data["repeats"] * len(data["cases"])
        if "probe_tokens" in data:
            item["estimate"] = info["probe_estimate"]
        if "matches" in data:
            match = linked(data, (sources or {}).get(signal["source"]), info)
            profile = dict(profile, public_evidence=match)
        if signal and signal["source"] + ".public" in (errors or {}):
            profile = dict(profile, failed_sources=[signal["source"]])
        score, source = public(profile, signal)
        if score is None:
            item["public_gap"] = source
        else:
            item["public"] = source
        history = local(groups.get(info["config"], []), info)
        if history and not profile.get("incomplete_history"):
            item["history"] = history
        pending.append((item, score))
    if not pending and not waiting:
        return
    # Отличающиеся условия публикации не образуют общего рейтинга.
    protocols = {(r["public"].get("version"), r["public"].get("format"), r["public"].get("published_run"))
                 for r, _ in pending if "public" in r}
    if len(protocols) > 1:
        for item, _ in pending:
            item.pop("public", None)
            item["public_gap"] = "Разные редакции или условия открытых испытаний."
        pending = [(item, None) for item, _ in pending]
    ranking = sorted(pending, key=lambda pair: priority(*pair, job, plan["priority"]))
    ordered, remaining = [], [item for item, _ in ranking]
    for number, item in enumerate(remaining, 1):
        item["rank"] = number
    need_models = max(0, job.get("min_models", 2) - len(models))
    need_providers = max(0, job.get("min_providers", 1) - len(providers))
    while remaining and not selected and not waiting:
        if len(providers) < job.get("min_providers", 1):
            options = [r for r in remaining if r["provider"] not in providers]
            reason = "Нужен другой поставщик."
        elif len(models) < job.get("min_models", 2):
            options = [r for r in remaining if (r["provider"], r["model"]) not in models]
            reason = "Нужна ещё одна модель."
        elif not ordered and (not report["candidates"] or conflict):
            options = remaining
            reason = ("Нужна альтернатива для совместимого состава." if conflict else
                      "Нет варианта, который прошёл проверку.")
        else:
            break
        if not options:
            break
        item = options[0]
        item["reason"] = reason
        remaining.remove(item)
        ordered.append(item)
        providers.add(item["provider"])
        models.add((item["provider"], item["model"]))
    for item in remaining:
        item["reason"] = ("Сначала оцените полученные ответы." if waiting else
                          "Состав уже подобран." if selected else "Дополнительный вариант для сравнения.")
    review = dict(priority=plan["priority"], signal=signal, missing_models=need_models,
                  missing_providers=need_providers, awaiting_grade=waiting,
                  recommended=[r["agent"] for r in ordered], calls=sum(r["calls"] for r in ordered),
                  queue=ordered + remaining, currency=plan["currency"])
    if not selected and not waiting:
        review["uncovered_models"] = max(0, job.get("min_models", 2) - len(models))
        review["uncovered_providers"] = max(0, job.get("min_providers", 1) - len(providers))
    if ordered and "probe_tokens" in data:
        review.update(tokens_per_call=data["probe_tokens"],
                      estimate=display(sum(amount(r["estimate"]) for r in ordered)))
    report["screening"] = review
