"""Span structure with an in-memory exporter (skipped without the optional opentelemetry packages)."""
import pytest

pytest.importorskip("opentelemetry.sdk")
from opentelemetry.sdk.trace import TracerProvider  # noqa: E402
from opentelemetry.sdk.trace.export import SimpleSpanProcessor  # noqa: E402
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter  # noqa: E402

from secqa import agent, backends, tracing  # noqa: E402


@pytest.fixture
def spans(monkeypatch):
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    monkeypatch.setattr(tracing, "_ready", True)
    monkeypatch.setattr(tracing, "_tracer", provider.get_tracer("test"))
    monkeypatch.delenv("SECQA_TRACE_CONTENT", raising=False)
    return exporter


def test_model_call_span_has_genai_attributes(spans):
    reply = {"message": {"role": "assistant", "content": "ok"}, "prompt_eval_count": 5, "eval_count": 2}

    class R:
        status_code = 200

        def raise_for_status(self):
            pass

        def json(self):
            return reply
    with tracing.span("secqa.ask"):
        backends.complete("qwen3:8b", [{"role": "user", "content": "q"}], role="planner", post=lambda *a, **k: R())
    chat, root = spans.get_finished_spans()
    assert chat.parent.span_id == root.context.span_id
    a = chat.attributes
    assert a["gen_ai.request.model"] == "qwen3:8b" and a["secqa.role"] == "planner"
    assert (a["gen_ai.usage.input_tokens"], a["gen_ai.usage.output_tokens"]) == (5, 2)
    assert "gen_ai.input.messages" not in a


def test_agent_tools_get_spans_without_editing_the_frozen_module(spans, monkeypatch):
    monkeypatch.setattr(agent, "_chat", agent._chat)
    monkeypatch.setattr(agent, "FUNCS", {"get_fact": lambda **k: {"found": True, "value": 1}})
    backends.install_agent_backend()
    backends.install_agent_backend()                        # idempotent: wrapped once
    assert agent.FUNCS["get_fact"](ticker="NVDA") == {"found": True, "value": 1}
    (s,) = spans.get_finished_spans()
    assert s.name == "tool get_fact" and s.attributes["secqa.tool.found"] is True
    assert agent._chat is backends.agent_chat
