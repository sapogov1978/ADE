"""Qwen через совместимый интерфейс Alibaba Cloud Model Studio."""

from _api import chat_answer, chat_request, serve

VERSION = "0.3.0"


def endpoint(region, model):
    domains = {"singapore": "dashscope-intl.aliyuncs.com",
               "beijing": "dashscope.aliyuncs.com", "hong_kong": "cn-hongkong.dashscope.aliyuncs.com"}
    return domains[region], "/compatible-mode/v1/chat/completions"


def build(request, key):
    body = chat_request(request)
    body["enable_thinking"] = request.get("reasoning") == "on"
    return {"Authorization": "Bearer " + key}, body


if __name__ == "__main__":
    serve("qwen", VERSION, endpoint, build, chat_answer, ('on', 'off'))
