"""DeepSeek через Chat Completions."""

from _api import chat_answer, chat_request, serve

VERSION = "0.3.0"


def endpoint(region, model):
    return "api.deepseek.com", "/chat/completions"


def build(request, key):
    body = chat_request(request)
    mode = request.get("reasoning")
    if mode:
        body["thinking"] = {"type": "disabled" if mode == "off" else "enabled"}
        if mode != "off":
            body["reasoning_effort"] = mode
    return {"Authorization": "Bearer " + key}, body


if __name__ == "__main__":
    serve("deepseek", VERSION, endpoint, build, chat_answer, ('off', 'low', 'high', 'max'))
