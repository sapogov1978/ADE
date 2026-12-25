"""OpenRouter. Один текстовый запрос без замены запрошенной модели."""

from _api import chat_answer, chat_request, exchange
from decimal import Decimal
import json
import os
import re
import sys
from http.client import HTTPException

VERSION = "0.1.0"
HOST = "openrouter.ai"
PATH = "/api/v1/chat/completions"
MODES = ("none", "minimal", "low", "medium", "high", "xhigh", "max")


def handle(request):
    model = request["model"]
    effort = request.get("reasoning")
    if (request["api"] != 1 or not re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._:-]+", model)
            or effort is not None and effort not in MODES):
        sys.exit(45)
    reply = dict(api=1, model=model)
    if effort:
        reply["reasoning"] = effort
    if request["action"] == "describe":
        return dict(reply, adapter="openrouter", version=VERSION, engine=HOST + PATH,
                    delivery="external", available=True, tools=[])
    if request["action"] != "run":
        sys.exit(45)
    key = os.environ.pop("JEBIGA_API_KEY", "")
    if not key:
        sys.exit(40)
    body = chat_request(request)
    body["provider"] = {"allow_fallbacks": False, "require_parameters": True}
    if effort:
        body["reasoning"] = {"effort": effort, "exclude": True}
    data = exchange(HOST, PATH, {"Authorization": "Bearer " + key}, body)
    actual, answer, usage = chat_answer(data)
    if actual != model:
        sys.exit(46)
    if not isinstance(answer, str) or not answer.strip() or key in answer:
        sys.exit(44)
    raw = data.get("usage", {})
    written = (raw.get("prompt_tokens_details") or {}).get("cache_write_tokens", 0)
    if written:
        if type(written) is not int or not 0 <= written <= usage["input_tokens"] - usage.get("cached_input_tokens", 0):
            sys.exit(44)
        usage["input_tokens"] -= written
        usage["cache_write_input_tokens"] = written
    if raw.get("cost") is not None:
        cost = Decimal(str(raw["cost"])) * 10**12
        if cost.is_finite() and 0 <= cost <= 10**25 and cost == cost.to_integral_value():
            usage["provider_usd_pico"] = int(cost)
    return dict(reply, id=request["id"], result=answer, usage=usage)


if __name__ == "__main__":
    try:
        print(json.dumps(handle(json.load(sys.stdin))))
    except (OSError, HTTPException):
        sys.exit(47)
    except (ValueError, ArithmeticError, TypeError, AttributeError, KeyError, IndexError):
        sys.exit(44)
