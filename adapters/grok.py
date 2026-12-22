"""Grok через Responses API."""

from _api import counts, serve

VERSION = "0.2.0"


def endpoint(region, model):
    return "api.grok.com", "/v1/responses"


def build(request, key):
    body = dict(model=request["model"], store=False, input=[
        dict(role="system", content=request["instructions"]),
        dict(role="user", content=request["context"])])
    return {"Authorization": "Bearer " + key}, body


def parse(data):
    if data.get("status") != "completed" or data.get("error"):
        raise ValueError
    parts = [part["text"] for item in data["output"]
             if item.get("type") == "message" and item.get("role") == "assistant"
             for part in item["content"] if part["type"] == "output_text"]
    return data["model"], "\n".join(parts), counts(data.get("usage", {}),
        input_tokens="input_tokens", output_tokens="output_tokens")


if __name__ == "__main__":
    serve("grok", VERSION, endpoint, build, parse)
