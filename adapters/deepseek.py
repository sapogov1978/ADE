"""DeepSeek через Chat Completions."""

from _api import chat_answer, chat_request, serve

VERSION = "0.2.0"


def endpoint(region, model):
    return "api.deepseek.com", "/chat/completions"


def build(request, key):
    return {"Authorization": "Bearer " + key}, chat_request(request)


if __name__ == "__main__":
    serve("deepseek", VERSION, endpoint, build, chat_answer)
