"""Gemini Developer API через generateContent."""

from _api import counts, serve

VERSION = "0.3.0"


def endpoint(region, model):
    return "generativelanguage.googleapis.com", "/v1beta/models/" + model + ":generateContent"


def build(request, key):
    body = dict(
        systemInstruction=dict(parts=[dict(text=request["instructions"])]),
        contents=[dict(role="user", parts=[dict(text=request["context"])])])
    if "reasoning" in request:
        body["generationConfig"] = {"thinkingConfig": {"thinkingLevel": request["reasoning"].upper()}}
    return {"x-goog-api-key": key}, body


def parse(data):
    answer = data["candidates"][0]
    if answer["finishReason"] != "STOP" or answer["content"]["role"] != "model":
        raise ValueError
    parts = [p["text"] for p in answer["content"]["parts"] if "text" in p and not p.get("thought")]
    return data["modelVersion"], "\n".join(parts), counts(data.get("usageMetadata", {}),
        input_tokens="promptTokenCount", output_tokens="candidatesTokenCount", thinking_tokens="thoughtsTokenCount",
        cached_input_tokens="cachedContentTokenCount")


if __name__ == "__main__":
    serve("gemini", VERSION, endpoint, build, parse, ('minimal', 'low', 'medium', 'high'))
