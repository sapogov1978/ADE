"""Gemini Developer API через generateContent."""

from _api import counts, serve

VERSION = "0.1.0"


def endpoint(region, model):
    return "generativelanguage.googleapis.com", "/v1beta/models/" + model + ":generateContent"


def build(request, key):
    return {"x-goog-api-key": key}, dict(
        systemInstruction=dict(parts=[dict(text=request["instructions"])]),
        contents=[dict(role="user", parts=[dict(text=request["context"])])])


def parse(data):
    answer = data["candidates"][0]
    if answer["finishReason"] != "STOP" or answer["content"]["role"] != "model":
        raise ValueError
    parts = [p["text"] for p in answer["content"]["parts"] if "text" in p and not p.get("thought")]
    return data["modelVersion"], "\n".join(parts), counts(data.get("usageMetadata", {}),
        input_tokens="promptTokenCount", output_tokens="candidatesTokenCount", thinking_tokens="thoughtsTokenCount")


if __name__ == "__main__":
    serve("gemini", VERSION, endpoint, build, parse)
