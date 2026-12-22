"""Claude через Anthropic Messages API."""

from _api import counts, serve

VERSION = "0.1.0"


def endpoint(region, model):
    return "api.anthropic.com", "/v1/messages"


def build(request, key):
    headers = {"x-api-key": key, "anthropic-version": "2023-06-01"}
    return headers, dict(model=request["model"], max_tokens=4096, system=request["instructions"],
                         messages=[dict(role="user", content=request["context"])])


def parse(data):
    if data["stop_reason"] != "end_turn" or data["role"] != "assistant":
        raise ValueError
    parts = [part["text"] for part in data["content"] if part["type"] == "text"]
    return data["model"], "\n".join(parts), counts(data.get("usage", {}),
        input_tokens="input_tokens", output_tokens="output_tokens")


if __name__ == "__main__":
    serve("claude", VERSION, endpoint, build, parse)
