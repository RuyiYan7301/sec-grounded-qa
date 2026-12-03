"""Model calls for the v0.2 engine, with the same options as v0.1 and per-call accounting.

Options (docs/engine-v0.2-decisions.md): qwen3:8b through Ollama /api/chat, think false, temperature 0,
num_ctx 16384, no automatic model switch. Every call is recorded with its role, latency and the token
counts the server reports. The call itself goes through `secqa.backends` (Ollama by default, or any
OpenAI-compatible endpoint).
"""
import json
import re

from .. import backends

OPTIONS = {"temperature": backends.TEMPERATURE, "num_ctx": backends.NUM_CTX}
OllamaUnavailable = backends.ModelUnavailable   # kept name: callers catch it


class CallLog:
    """Model calls of one item: role, latency, tokens."""

    def __init__(self):
        self.calls = []

    def add(self, role, seconds, out):
        self.calls.append({"role": role, "seconds": round(seconds, 3),
                           "prompt_tokens": out.get("prompt_tokens"), "output_tokens": out.get("output_tokens")})

    def summary(self):
        return {"model_calls": len(self.calls), "seconds": round(sum(c["seconds"] for c in self.calls), 3),
                "by_role": [c["role"] for c in self.calls]}


def strip_think(text):
    """Remove reasoning blocks some builds emit despite think=false (as v0.1 does)."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    return text.split("</think>")[-1].strip()


def chat(messages, role, log, model=None, fmt=None, post=None):
    """One model call. `fmt` is a structured-output format (a JSON schema, or "json") or None.
    `post` is injectable so tests never reach a model."""
    from .. import config
    out = backends.complete(model or config.DEFAULT_MODEL, messages, role=role, fmt=fmt, post=post)
    log.add(role, out["seconds"], out)
    return strip_think(out["message"].get("content", ""))


def parse_json(text):
    """The first JSON object in a model reply, or None."""
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        m = re.search(r"\{.*\}", text or "", flags=re.S)
        if m:
            try:
                return json.loads(m.group(0))
            except json.JSONDecodeError:
                return None
    return None
