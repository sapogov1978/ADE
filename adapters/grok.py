"""Grok через Responses API."""

from _api import counts, detail, serve

VERSION = "0.3.0"


def endpoint(region, model):
    return "api.grok.com", "/v1/responses"


def build(request, key):
    body = dict(model=request["model"], store=False, input=[
        dict(role="system", content=request["instructions"]),
        dict(role="user", content=request["context"])])
    if "reasoning" in request:
        body["reasoning"] = {"effort": request["reasoning"]}
    return {"Authorization": "Bearer " + key}, body


def parse(data):
    if data.get("status") != "completed" or data.get("error"):
        raise ValueError
    parts = [part["text"] for item in data["output"]
             if item.get("type") == "message" and item.get("role") == "assistant"
             for part in item["content"] if part["type"] == "output_text"]
    raw = data.get("usage", {})
    usage = counts(raw, input_tokens="input_tokens", output_tokens="output_tokens")
    usage.update(detail(raw, "input_tokens_details", "cached_tokens", "cached_input_tokens"))
    usage.update(detail(raw, "output_tokens_details", "reasoning_tokens", "reasoning_output_tokens"))
    return data["model"], "\n".join(parts), usage


if __name__ == "__main__":
    serve("grok", VERSION, endpoint, build, parse, ('none', 'low', 'medium', 'high', 'xhigh'))
