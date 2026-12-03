import pytest

from secqa import agent, backends, tracing
from secqa.engine import llm


class Resp:
    def __init__(self, data, status=200):
        self._data, self.status_code = data, status

    def json(self):
        return self._data

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(self.status_code)


def capture(reply):
    seen = {}

    def post(url, json=None, headers=None, timeout=None):
        seen.update(url=url, body=json, headers=headers or {})
        return Resp(reply)
    return post, seen


OLLAMA_REPLY = {"message": {"role": "assistant", "content": "ok"}, "prompt_eval_count": 7, "eval_count": 3}
MSGS = [{"role": "system", "content": "s"}, {"role": "user", "content": "q"}]


@pytest.fixture(autouse=True)
def ollama_default(monkeypatch):
    monkeypatch.delenv("SECQA_BACKEND", raising=False)
    monkeypatch.delenv("SECQA_TRACE", raising=False)


@pytest.mark.parametrize("tools_on,fmt", [(True, None), (False, "json")])
def test_agent_body_matches_the_frozen_agent(monkeypatch, tools_on, fmt):
    frozen_post, frozen = capture(OLLAMA_REPLY)
    monkeypatch.setattr(agent.requests, "post", frozen_post)
    agent._chat("qwen3:8b", MSGS, {"tokens_in": 0, "tokens_out": 0, "llm_calls": 0}, tools_on=tools_on, fmt=fmt)

    new_post, new = capture(OLLAMA_REPLY)
    monkeypatch.setattr(backends.requests, "post", new_post)
    sess = {"tokens_in": 0, "tokens_out": 0, "llm_calls": 0}
    msg = backends.agent_chat("qwen3:8b", MSGS, sess, tools_on=tools_on, fmt=fmt)
    assert new["url"] == frozen["url"] and new["body"] == frozen["body"]
    assert msg["content"] == "ok" and sess == {"tokens_in": 7, "tokens_out": 3, "llm_calls": 1}


def test_engine_chat_keeps_its_ollama_body():
    post, seen = capture(OLLAMA_REPLY)
    log = llm.CallLog()
    assert llm.chat(MSGS, "planner", log, model="qwen3:8b", fmt={"type": "object"}, post=post) == "ok"
    assert seen["body"] == {"model": "qwen3:8b", "messages": MSGS, "stream": False, "think": False,
                            "options": {"temperature": 0, "num_ctx": 16384}, "format": {"type": "object"}}
    assert log.calls[0]["role"] == "planner" and log.calls[0]["prompt_tokens"] == 7


def test_openai_messages_carry_tool_call_ids():
    msgs = MSGS + [{"role": "assistant", "content": "",
                    "tool_calls": [{"function": {"name": "get_fact", "arguments": {"ticker": "NVDA"}}},
                                   {"function": {"name": "filer_info", "arguments": {}}}]},
                   {"role": "tool", "content": "{}", "tool_name": "get_fact"},
                   {"role": "tool", "content": "{}", "tool_name": "filer_info"}]
    out = backends.to_openai_messages(msgs)
    calls = out[2]["tool_calls"]
    assert calls[0]["function"]["arguments"] == '{"ticker": "NVDA"}'
    assert [m["tool_call_id"] for m in out[3:]] == [calls[0]["id"], calls[1]["id"]]


def test_openai_backend_request_and_reply(monkeypatch):
    monkeypatch.setenv("SECQA_BACKEND", "openai")
    monkeypatch.setenv("SECQA_BASE_URL", "http://vllm.local/v1/")
    monkeypatch.setenv("SECQA_API_KEY", "k")
    reply = {"choices": [{"message": {"role": "assistant", "content": None, "tool_calls": [
        {"id": "c1", "type": "function", "function": {"name": "get_fact", "arguments": '{"ticker": "AAPL"}'}}]}}],
        "usage": {"prompt_tokens": 11, "completion_tokens": 2}}
    post, seen = capture(reply)
    out = backends.complete("m", MSGS, tools=[{"type": "function"}], fmt={"type": "object"}, post=post)
    assert seen["url"] == "http://vllm.local/v1/chat/completions"
    assert seen["headers"] == {"Authorization": "Bearer k"}
    assert seen["body"]["response_format"]["type"] == "json_schema" and seen["body"]["temperature"] == 0
    assert out["message"]["tool_calls"][0]["function"]["arguments"] == {"ticker": "AAPL"}
    assert (out["prompt_tokens"], out["output_tokens"]) == (11, 2)


def test_openai_backend_reports_a_refused_key(monkeypatch):
    monkeypatch.setenv("SECQA_BACKEND", "openai")
    with pytest.raises(backends.ModelUnavailable, match="SECQA_API_KEY"):
        backends.complete("m", MSGS, post=lambda *a, **k: Resp({}, status=401))


def test_unknown_backend_is_an_error(monkeypatch):
    monkeypatch.setenv("SECQA_BACKEND", "nope")
    with pytest.raises(ValueError):
        backends.backend()


def test_frozen_agent_path_is_kept_by_default(monkeypatch):
    frozen = agent._chat
    monkeypatch.setattr(agent, "_chat", frozen)
    backends.install_agent_backend()
    assert agent._chat is frozen
    monkeypatch.setenv("SECQA_BACKEND", "openai")
    backends.install_agent_backend()
    assert agent._chat is backends.agent_chat


def test_tracing_is_a_no_op_when_off():
    with tracing.span("x", a=1) as s:
        s.set("b", 2)
    assert not tracing.enabled()
