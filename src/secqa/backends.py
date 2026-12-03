"""Model backends: the one place where the system calls a language model.

Two wire formats cover the servers people run:

- ``ollama`` (default): Ollama's native ``/api/chat``. The request body is exactly what every evaluated run
  used (think off, temperature 0, num_ctx 16384), so results stay reproducible.
- ``openai``: any OpenAI-compatible ``/chat/completions`` endpoint: vLLM, SGLang, LM Studio, llama.cpp
  server, OpenAI, OpenRouter, Gemini's OpenAI-compatible endpoint.
- ``anthropic``: Claude through the official Anthropic SDK (``pip install -e ".[anthropic]"``; credentials from
  ANTHROPIC_API_KEY or an ``ant auth login`` profile). Thinking stays at the model's default; the raw content
  blocks of each reply are kept on the message and sent back unchanged on the next turn.

Callers pass and receive messages in one shape (Ollama's): tool-call arguments are dicts, and tool results are
``{"role": "tool", "content": ..., "tool_name": ...}``. The ``openai`` adapter converts both ways, including the
tool-call ids that format needs.

Settings (environment or .env):
    SECQA_BACKEND   ollama | openai | anthropic (default: ollama)
    SECQA_BASE_URL  OpenAI-compatible base URL (default: https://api.openai.com/v1)
    SECQA_API_KEY   key for that endpoint (falls back to OPENAI_API_KEY); never logged
"""
import json
import os
import time

import requests

from . import config, tracing

BACKENDS = ("ollama", "openai", "anthropic")
TEMPERATURE = 0
NUM_CTX = 16384


class ModelUnavailable(RuntimeError):
    """The configured model server cannot be reached, or it does not have the model."""


def backend():
    b = os.environ.get("SECQA_BACKEND", "ollama").strip().lower()
    if b not in BACKENDS:
        raise ValueError(f"SECQA_BACKEND must be one of {BACKENDS}, not {b!r}")
    return b


def base_url():
    return os.environ.get("SECQA_BASE_URL", "https://api.openai.com/v1").rstrip("/")


def _api_key():
    return os.environ.get("SECQA_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""


def describe():
    """Where model calls go, for `secqa doctor` and run records (no secrets)."""
    b = backend()
    return {"backend": b, "endpoint": {"ollama": config.OLLAMA_HOST, "anthropic": "Anthropic API"}.get(b) or base_url()}


def complete(model, messages, *, role="chat", tools=None, fmt=None, post=None, timeout=900):
    """One model call. Returns {"message", "prompt_tokens", "output_tokens", "seconds"}.

    `fmt` is "json" or a JSON schema for structured output; `tools` are OpenAI-style function specs.
    `post` replaces requests.post (tests never reach a model)."""
    post = post or requests.post
    kind = backend()
    with tracing.llm_span(role=role, model=model, backend=kind, messages=messages) as span:
        t0 = time.perf_counter()
        if kind == "ollama":
            out = _ollama(model, messages, tools, fmt, post, timeout)
        elif kind == "anthropic":
            out = _anthropic(model, messages, tools, fmt, timeout)
        else:
            out = _openai(model, messages, tools, fmt, post, timeout)
        out["seconds"] = time.perf_counter() - t0
        span.record(out)
    return out


# ---------------------------------------------------------------- Ollama

def _ollama(model, messages, tools, fmt, post, timeout):
    body = {"model": model, "messages": messages, "stream": False, "think": False,
            "options": {"temperature": TEMPERATURE, "num_ctx": NUM_CTX}}
    if tools:
        body["tools"] = tools
    if fmt is not None:
        body["format"] = fmt
    try:
        r = post(f"{config.OLLAMA_HOST}/api/chat", json=body, timeout=timeout)
    except requests.ConnectionError as e:
        raise ModelUnavailable(f"Cannot reach Ollama at {config.OLLAMA_HOST}. Start it with `ollama serve`.") from e
    if getattr(r, "status_code", 200) == 404:
        raise ModelUnavailable(f"Ollama has no model {model!r}. Pull it with `ollama pull {model}`.")
    r.raise_for_status()
    data = r.json()
    return {"message": data.get("message", {"role": "assistant", "content": ""}),
            "prompt_tokens": data.get("prompt_eval_count"), "output_tokens": data.get("eval_count")}


# ---------------------------------------------------------------- OpenAI-compatible

def to_openai_messages(messages):
    """Ollama-shaped messages -> OpenAI chat messages (tool-call ids and JSON-string arguments)."""
    out, pending, n = [], [], 0
    for m in messages:
        if m.get("role") == "assistant" and m.get("tool_calls"):
            calls = []
            for c in m["tool_calls"]:
                fn = c["function"]
                cid = c.get("id") or f"call_{n}"
                n += 1
                args = fn.get("arguments") or {}
                calls.append({"id": cid, "type": "function",
                              "function": {"name": fn["name"],
                                           "arguments": args if isinstance(args, str) else json.dumps(args)}})
            pending = [c["id"] for c in calls]
            out.append({"role": "assistant", "content": m.get("content") or None, "tool_calls": calls})
        elif m.get("role") == "tool":
            cid = pending.pop(0) if pending else f"call_{n}"
            out.append({"role": "tool", "tool_call_id": cid, "content": m.get("content", "")})
        else:
            out.append({"role": m["role"], "content": m.get("content", "")})
    return out


def from_openai_message(msg):
    """OpenAI assistant message -> Ollama shape (dict arguments, ids kept for the next request)."""
    calls = []
    for c in msg.get("tool_calls") or []:
        fn = c.get("function", {})
        args = fn.get("arguments") or "{}"
        try:
            args = json.loads(args) if isinstance(args, str) else args
        except json.JSONDecodeError:
            args = {}
        calls.append({"id": c.get("id"), "function": {"name": fn.get("name"), "arguments": args}})
    out = {"role": "assistant", "content": msg.get("content") or ""}
    if calls:
        out["tool_calls"] = calls
    return out


def response_format(fmt):
    if fmt is None:
        return None
    if fmt == "json":
        return {"type": "json_object"}
    return {"type": "json_schema", "json_schema": {"name": "output", "schema": fmt}}


def _openai(model, messages, tools, fmt, post, timeout):
    body = {"model": model, "messages": to_openai_messages(messages), "temperature": TEMPERATURE}
    if tools:
        body["tools"] = tools
    rf = response_format(fmt)
    if rf:
        body["response_format"] = rf
    headers = {"Authorization": f"Bearer {_api_key()}"} if _api_key() else {}
    url = f"{base_url()}/chat/completions"
    try:
        r = post(url, json=body, headers=headers, timeout=timeout)
    except requests.ConnectionError as e:
        raise ModelUnavailable(f"Cannot reach {base_url()}. Check SECQA_BASE_URL.") from e
    status = getattr(r, "status_code", 200)
    if status in (401, 403):
        raise ModelUnavailable(f"{base_url()} refused the key (HTTP {status}). Set SECQA_API_KEY.")
    if status == 404:
        raise ModelUnavailable(f"{base_url()} has no model {model!r}, or the URL is not an OpenAI-compatible base.")
    r.raise_for_status()
    data = r.json()
    usage = data.get("usage") or {}
    return {"message": from_openai_message(data["choices"][0]["message"]),
            "prompt_tokens": usage.get("prompt_tokens"), "output_tokens": usage.get("completion_tokens")}


# ---------------------------------------------------------------- Anthropic (official SDK)

PRICES = {   # USD per million input / output tokens, Anthropic list prices (cached 2026-11-03)
    "claude-sonnet-5-5": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50), "claude-opus-5-5": (4.00, 20.00)}
_UNSUPPORTED = {"pattern", "minItems", "maxItems", "uniqueItems", "minimum", "maximum", "multipleOf",
                "minLength", "maxLength", "format", "$schema", "$id", "title", "description"}
_client = None


def anthropic_schema(schema):
    """A JSON schema reduced to what structured outputs accept: oneOf -> anyOf, constraints the API does not
    support dropped (callers validate the full schema themselves), every object closed."""
    if isinstance(schema, list):
        return [anthropic_schema(x) for x in schema]
    if not isinstance(schema, dict):
        return schema
    out = {}
    for k, v in schema.items():
        if k in _UNSUPPORTED and not isinstance(v, dict):
            continue
        out["anyOf" if k == "oneOf" else k] = anthropic_schema(v)
    if out.get("type") == "object":
        out["additionalProperties"] = False
    return out


def to_anthropic(messages, tools):
    """Ollama-shaped messages -> (system, messages, tools) for the Messages API."""
    system, out, pending, n = [], [], [], 0
    for m in messages:
        role = m.get("role")
        if role == "system":
            if out:                    # a later operator note: keep it as user text
                out.append({"role": "user", "content": f"[note] {m.get('content', '')}"})
            else:
                system.append(m.get("content", ""))
        elif role == "assistant":
            if m.get("_anthropic"):    # this backend's own reply: send the blocks back unchanged
                blocks = m["_anthropic"]
            else:
                blocks = [{"type": "text", "text": m["content"]}] if m.get("content") else []
                for c in m.get("tool_calls") or []:
                    blocks.append({"type": "tool_use", "id": c.get("id") or f"toolu_{n}",
                                   "name": c["function"]["name"], "input": c["function"].get("arguments") or {}})
                    n += 1
            pending = [b["id"] for b in blocks if b.get("type") == "tool_use"]
            out.append({"role": "assistant", "content": blocks or [{"type": "text", "text": "(no text)"}]})
        elif role == "tool":
            block = {"type": "tool_result", "tool_use_id": pending.pop(0) if pending else f"toolu_{n}",
                     "content": m.get("content", "")}
            if out and out[-1]["role"] == "user" and isinstance(out[-1]["content"], list) and \
                    all(b.get("type") == "tool_result" for b in out[-1]["content"]):
                out[-1]["content"].append(block)   # all results of one turn in one user message
            else:
                out.append({"role": "user", "content": [block]})
        else:
            out.append({"role": "user", "content": m.get("content", "")})
    specs = [{"name": t["function"]["name"], "description": t["function"].get("description", ""),
              "input_schema": t["function"].get("parameters") or {"type": "object", "properties": {}}}
             for t in tools or []]
    return "\n\n".join(system), out, specs


def _strip_fences(text):
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1] if "\n" in t else ""
        t = t.rsplit("```", 1)[0]
    return t.strip()


def _anthropic(model, messages, tools, fmt, timeout):
    global _client
    import anthropic
    if _client is None:
        _client = anthropic.Anthropic(timeout=timeout)
    system, msgs, specs = to_anthropic(messages, tools)
    kw = {"model": model, "max_tokens": 16000, "messages": msgs}
    if system:
        kw["system"] = system
    if specs:
        kw["tools"] = specs
    if isinstance(fmt, dict):
        kw["output_config"] = {"format": {"type": "json_schema", "schema": anthropic_schema(fmt)}}
    try:
        r = _client.messages.create(**kw)
    except anthropic.AuthenticationError as e:
        raise ModelUnavailable("Anthropic refused the credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.") from e
    except anthropic.NotFoundError as e:
        raise ModelUnavailable(f"Anthropic has no model {model!r}.") from e
    except anthropic.APIConnectionError as e:
        raise ModelUnavailable("Cannot reach the Anthropic API.") from e
    text = "".join(b.text for b in r.content if b.type == "text")
    if fmt == "json":
        text = _strip_fences(text)
    msg = {"role": "assistant", "content": text,
           "_anthropic": [b.to_dict() for b in r.content], "_stop_reason": r.stop_reason}
    calls = [{"id": b.id, "function": {"name": b.name, "arguments": b.input}} for b in r.content if b.type == "tool_use"]
    if calls:
        msg["tool_calls"] = calls
    return {"message": msg, "prompt_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens}


def cost_usd(model, tokens_in, tokens_out):
    p = PRICES.get(model)
    return None if p is None else round((tokens_in * p[0] + tokens_out * p[1]) / 1e6, 4)


# ---------------------------------------------------------------- the frozen v0.1 agent

def agent_chat(model, msgs, sess, tools_on=True, fmt=None):
    """Drop-in for `agent._chat` (same signature and session accounting) that goes through this module.

    `src/secqa/agent.py` is part of the v0.2 benchmark freeze (data/eval/v0.2/manifest.json), so it is not
    edited. With the Ollama backend this sends the same request body as the frozen function
    (tests/test_backends.py checks it)."""
    from . import agent
    out = complete(model, msgs, role="agent" if tools_on else "judge",
                   tools=agent.TOOL_SPECS if tools_on else None, fmt=fmt or None)
    sess["tokens_in"] += out["prompt_tokens"] or 0
    sess["tokens_out"] += out["output_tokens"] or 0
    sess["llm_calls"] += 1
    return out["message"]


def _traced_tool(name, fn):
    def call(**args):
        with tracing.span(f"tool {name}", **{"gen_ai.operation.name": "execute_tool", "gen_ai.tool.name": name,
                                            "secqa.tool.args": args}) as s:
            out = fn(**args)
            if isinstance(out, dict):
                s.set("secqa.tool.found", out.get("found"))
                s.set("secqa.tool.error", out.get("error"))
            return out
    call.traced = True
    return call


def install_agent_backend():
    """Route the agent's model calls through this module when a non-Ollama backend or tracing is on, and give
    each tool call a span when tracing is on. Otherwise the frozen code path runs unchanged. (agent.py is frozen,
    so this patches its call function and tool table in memory.)"""
    from . import agent
    if backend() != "ollama" or tracing.enabled():
        agent._chat = agent_chat
    if tracing.enabled():
        for name, fn in list(agent.FUNCS.items()):
            if not getattr(fn, "traced", False):
                agent.FUNCS[name] = _traced_tool(name, fn)
