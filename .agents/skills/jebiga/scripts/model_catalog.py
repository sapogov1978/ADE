"""Каталоги моделей. Только фиксированные адреса. Проект и ключи не входят в публичные запросы."""

from decimal import Decimal, InvalidOperation
from http.client import HTTPSConnection
import json
import re
from urllib.parse import quote

import business_benchmarks as business
import connections

ROUTER = "https://openrouter.ai/api/v1/models"
LITE = "https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json"
AIDER = "https://raw.githubusercontent.com/Aider-AI/aider/main/aider/website/_data/polyglot_leaderboard.yml"
DOMAINS = {**business.DOMAINS, "programming": ("aider",), "finance": ("finbench",), "summarization": ("vectara",)}
DOMAIN = {name: domain for domain, names in DOMAINS.items() for name in names}
BENCHMARKS = {**business.SOURCES, "aider": AIDER,
              "vectara": "https://raw.githubusercontent.com/vectara/hallucination-leaderboard/main/README.md",
              "finbench": "https://raw.githubusercontent.com/FinamAILab/Finam-FinBench_public/main/README.md"}
SOURCES = {"openrouter": ROUTER, "litellm": LITE, **BENCHMARKS}
VENDORS = {"anthropic": "claude", "deepseek": "deepseek", "xai": "grok", "gemini": "gemini",
           "dashscope": "qwen"}
LISTS = {"deepseek": ("api.deepseek.com", "/models"), "grok": ("api.grok.com", "/v1/models"),
         "gemini": ("generativelanguage.googleapis.com", "/v1beta/models?pageSize=1000"),
         "claude": ("api.anthropic.com", "/v1/models?limit=100"),
         "openrouter": ("openrouter.ai", "/api/v1/models/user")}
REGIONS = {"singapore": "dashscope-intl.aliyuncs.com", "beijing": "dashscope.aliyuncs.com",
           "hong_kong": "cn-hongkong.dashscope.aliyuncs.com"}
MODES = {"none", "minimal", "low", "medium", "high", "xhigh", "max"}
LIMIT = 16 * 1024 * 1024


def read(host, path, headers=None):
    conn = HTTPSConnection(host, timeout=15)
    try:
        conn.request("GET", path, headers={"User-Agent": "JEBIGA/0.27", **(headers or {})})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError("Каталог недоступен.")
        data = response.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError("Каталог слишком большой.")
        return data.decode("utf-8")
    finally:
        conn.close()


def number(raw, scale=0):
    value = Decimal(str(raw))
    if not value.is_finite() or value.is_signed() or value > 10**12 or value.as_tuple().exponent < -24:
        raise ValueError("Нет фиксированной цены.")
    value = value.scaleb(scale)
    if value != value.quantize(Decimal("0.000001") if scale else Decimal("0.000000000001")):
        raise ValueError("Цена требует большей точности.")
    return format(value, "f")


def price(data, source):
    if not data:
        return None
    if data.get("overrides"):
        rules = data["overrides"]
        base = {k: v for k, v in data.items() if k != "overrides"}
        flat = price(base, source) or {}
        tiers = {}
        supported = {"min_prompt_tokens", "prompt", "completion", "input_cache_read", "input_cache_write",
                     "internal_reasoning", "request", "input_cache_write_1h", "audio", "input_audio_cache"}
        if source == ROUTER and isinstance(rules, list) and "per_million" in flat:
            for rule in rules:
                limit = rule.get("min_prompt_tokens")
                if (type(limit) is not int or limit < 0 or rule.keys() - supported or str(limit) in tiers):
                    break
                tier = price({**base, **rule}, source)
                if "per_million" not in tier:
                    break
                tiers[str(limit)] = tier
            else:
                return dict(flat, tiers=tiers)
        return dict(flat, source=source, conditions=rules, gap="У тарифа есть дополнительные условия.")
    try:
        incoming, outgoing = data["prompt"], data["completion"]
        units = dict(input=incoming, cached=data.get("input_cache_read", incoming),
                     write=data.get("input_cache_write", incoming), output=outgoing,
                     reasoning=data.get("internal_reasoning", outgoing))
        return dict(source=source, currency="USD", per_million={k: number(v, 6) for k, v in units.items()},
                    per_call=number(data.get("request", 0)))
    except (KeyError, ValueError, InvalidOperation):
        return dict(source=source, gap="Нет однозначной ставки для текстового вызова.")


def router(data):
    models = {}
    for item in data["data"]:
        name = item["id"]
        arch = item.get("architecture") or {}
        if ("text" not in arch.get("output_modalities", ["text"]) or
                "text" not in arch.get("input_modalities", ["text"]) or name.endswith(":batch")):
            continue
        reasoning = item.get("reasoning") or {}
        params = item.get("supported_parameters") or []
        models[name] = dict(model=name, provider="openrouter", context=item.get("context_length"),
                            output=(item.get("top_provider") or {}).get("max_completion_tokens"),
                            parameters=params, tools="tools" in params, reasoning=reasoning or "reasoning" in params,
                            modes=sorted(MODES.intersection(reasoning.get("supported_efforts") or [])),
                            limits=item.get("per_request_limits"), expires=item.get("expiration_date"),
                            tariff=price(item.get("pricing"), ROUTER))
    return models


def direct(data):
    models = {}
    for key, item in data.items():
        vendor = item.get("litellm_provider")
        if vendor not in VENDORS or item.get("mode") not in ("chat", "responses"):
            continue
        name = key.removeprefix(vendor + "/")
        if "/" in name:
            continue
        rates = {dst: item[src] for src, dst in (
            ("input_cost_per_token", "prompt"), ("output_cost_per_token", "completion"),
            ("cache_read_input_token_cost", "input_cache_read"),
            ("cache_creation_input_token_cost", "input_cache_write"),
            ("output_cost_per_reasoning_token", "internal_reasoning")) if src in item}
        conditions = {k: v for k, v in item.items() if "_above_" in k and not k.endswith("_batches")}
        if conditions:
            rates["overrides"] = conditions
        rec = dict(provider=VENDORS[vendor], model=name, context=item.get("max_input_tokens"),
                   output=item.get("max_output_tokens"), tools=item.get("supports_function_calling"),
                   reasoning=item.get("supports_reasoning"), modes=[], tariff=price(rates, LITE))
        # Публичная цена без региона и окна тарификации не определяет ставку конкретного договора.
        if rec["tariff"] and rec["provider"] in ("deepseek", "qwen"):
            rec["tariff"]["gap"] = "Уточните время или регион тарифа у поставщика."
        models.setdefault(rec["provider"], {})[name] = rec
    return models


def results(text):
    """Извлечь только числовые итоги и подписи. Команды из внешнего файла не исполняются."""
    records = []
    for case in re.split(r"(?m)^- dirname: ", text)[1:]:
        fields = dict(re.findall(r"(?m)^  (model|test_cases|pass_num_2|total_cost|commit_hash|edit_format|reasoning_effort): ([^\r\n]{1,180})$", case))
        try:
            total, passed = int(fields["test_cases"]), int(fields["pass_num_2"])
            if 0 <= passed <= total and total > 0:
                route = re.search(r"(?m)^  command: .*?--model[ =]([A-Za-z0-9_./:-]+)(?:\s|$)", case)
                records.append(dict(model=fields["model"], route=route.group(1) if route else None,
                                    cases=total, passed=passed, test=case.splitlines()[0][:128],
                                    version=fields.get("commit_hash"), format=fields.get("edit_format"),
                                    mode=fields.get("reasoning_effort"), reported_usd=fields.get("total_cost")))
        except (KeyError, IndexError, ValueError):
            continue
    if not records:
        raise ValueError("Нет результатов Aider.")
    return records


def public(source):
    host, _, path = SOURCES[source].removeprefix("https://").partition("/")
    raw = read(host, "/" + path)
    if source in business.SOURCES:
        return business.parse(source, raw, read)
    if source in BENCHMARKS:
        return {"aider": results, "vectara": summaries, "finbench": finance}[source](raw)
    data = json.loads(raw)
    return router(data) if source == "openrouter" else direct(data)


def claude_capabilities(item, entry):
    caps = item.get("capabilities") or {}
    effort = caps.get("effort") or {}
    if effort.get("supported") is True:
        entry["modes"] = [level for level in ("low", "medium", "high", "xhigh", "max")
                          if (effort.get(level) or {}).get("supported") is True]
    if "thinking" in caps:
        entry["reasoning"] = (caps["thinking"] or {}).get("supported")
    tools = caps.get("server_tools") or {}
    if tools.get("supported") is True:
        entry["server_tools"] = sorted(k for k, v in tools.items()
                                       if isinstance(v, dict) and v.get("supported") is True)
    entry.update(lifecycle=item.get("lifecycle"), expires=item.get("retires_at"))


def account(name, options, public_models):
    if name == "ollama":
        ids = connections.local_models()
        if ids is None:
            raise ValueError("Нет связи с Ollama.")
        return {model: dict(model=model, provider=name, modes=[], tariff=None) for model in ids}
    if name == "qwen":
        host, path = REGIONS[options["region"]], "/compatible-mode/v1/models"
    else:
        host, path = LISTS[name]
    cfg = dict(adapter=name, **options)
    connections.validate_options(connections.providers()[name], cfg)
    key = connections.get_key(cfg)
    headers = {"Authorization": "Bearer " + key}
    if name == "claude":
        headers = {"x-api-key": key, "anthropic-version": "2023-06-01"}
    if name == "gemini":
        headers = {"x-goog-api-key": key}
    models, suffix = {}, ""
    for _ in range(20):
        raw = read(host, path + suffix, headers)
        if key in raw:
            raise ValueError("Каталог содержит служебные данные.")
        data = json.loads(raw)
        if name == "openrouter":
            return router(data)
        for item in data["models" if name == "gemini" else "data"]:
            if name == "gemini":
                if "generateContent" not in item.get("supportedGenerationMethods", []):
                    continue
                model = item["name"].removeprefix("models/")
            else:
                model = item["id"]
            if not isinstance(model, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,159}", model):
                continue
            entry = dict(public_models.get(model, {}), provider=name, model=model)
            if name == "claude":
                if item.get("lifecycle") == "retired":
                    continue
                claude_capabilities(item, entry)
            elif name == "gemini" and type(item.get("thinking")) is bool:
                entry["reasoning"] = item["thinking"]
            for field, provider_field in (("context", "inputTokenLimit" if name == "gemini" else "max_input_tokens"),
                                          ("output", "outputTokenLimit" if name == "gemini" else "max_tokens")):
                if item.get(provider_field):
                    entry[field] = item[provider_field]
            models[model] = entry
        if name == "claude" and data.get("has_more"):
            suffix = "&after_id=" + quote(data["last_id"], safe="")
        elif name == "gemini" and data.get("nextPageToken"):
            suffix = "&pageToken=" + quote(data["nextPageToken"], safe="")
        else:
            return models
    raise ValueError("Не удалось получить все страницы реестра.")


def percent(value):
    if not re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]+)?\s*%", value):
        raise ValueError("Проверьте формат доли.")
    n = Decimal(value.rstrip("% "))
    if n > 100:
        raise ValueError("Доля превышает 100 процентов.")
    return str(n)


def summaries(text):
    """Показатели точности пересказа и частоты ответа используют разные основания."""
    block = text.split("<!-- LEADERBOARD_START -->")[1].split("<!-- LEADERBOARD_END -->")[0]
    header, _, *lines = [line for line in block.splitlines() if line.startswith("|")]
    if not header.startswith("|Model|Hallucination Rate|Factual Consistency Rate|Answer Rate|"):
        raise ValueError("Изменились показатели Vectara.")
    rows = []
    for line in lines:
        name, errors, factual, answered, _ = [s.strip() for s in line.strip("|").split("|")]
        if not re.fullmatch(r"[\w./:@-]{1,180}", name):
            raise ValueError("Неизвестная модель в таблице Vectara.")
        rows.append(dict(model=name, test="summary", hallucination_pct=percent(errors),
                         consistency_pct=percent(factual), answered_pct=percent(answered)))
    return rows


def finance(text):
    """Сохраняет три независимые оценки FinBench без округления и переноса между задачами."""
    rows = []
    for test in ("domain_rank_public_benchs", "exams_like_rank", "trading_rank"):
        section = text.split("**Table: `" + test + "`**")[1].strip().split("\n\n")[0]
        header, _, *lines = section.splitlines()
        if header.count("avg_score") != 3 or not lines:
            raise ValueError("Изменилась таблица FinBench.")
        for line in lines:
            fields = [f.strip() for f in line.strip().strip("|").split("|")]
            if len(fields) != 6:
                raise ValueError("Изменилось число полей FinBench.")
            for model, score in zip(fields[::2], fields[1::2]):
                if not model and not score:
                    continue
                if not re.fullmatch(r"[\w.-]{1,160}", model) or not re.fullmatch(r"0\.\d+|1\.0+", score):
                    raise ValueError("Неизвестная оценка FinBench.")
                rows.append(dict(model=model, test=test, avg_score=score))
    return rows
