"""Optional OpenTelemetry tracing: one span per question, one child span per model call.

Off unless SECQA_TRACE is set, and a no-op when the `opentelemetry` packages are not installed
(`pip install -e ".[trace]"`). Model-call spans use the OpenTelemetry GenAI semantic conventions
(gen_ai.* attributes; the conventions are still marked Development upstream, so names may change).

    SECQA_TRACE=otlp     export over OTLP/HTTP to OTEL_EXPORTER_OTLP_ENDPOINT
                         (default http://localhost:6006/v1/traces, a local Arize Phoenix)
    SECQA_TRACE=console  print spans to stderr
    SECQA_TRACE_CONTENT=1  also record prompts and replies (off by default: they can be long)

Any OTLP backend works (Phoenix, Langfuse, Jaeger, Grafana Tempo).
"""
import json
import os
from contextlib import contextmanager

_tracer = None
_ready = False


def _setup():
    global _tracer, _ready
    if _ready:
        return _tracer
    _ready = True
    mode = os.environ.get("SECQA_TRACE", "").strip().lower()
    if not mode:
        return None
    try:
        from opentelemetry import trace
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter, SimpleSpanProcessor
    except ImportError:
        return None
    provider = TracerProvider(resource=Resource.create({"service.name": "secqa"}))
    if mode == "console":
        provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
    else:
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        endpoint = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:6006/v1/traces")
        provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint)))
    trace.set_tracer_provider(provider)
    _tracer = trace.get_tracer("secqa")
    return _tracer


def enabled():
    return _setup() is not None


class _Span:
    def __init__(self, span):
        self.span = span

    def set(self, key, value):
        if self.span is not None and value is not None:
            self.span.set_attribute(key, value if isinstance(value, (str, bool, int, float)) else json.dumps(value))

    def record(self, out):
        """Usage and timing of one model call (from backends.complete)."""
        self.set("gen_ai.usage.input_tokens", out.get("prompt_tokens"))
        self.set("gen_ai.usage.output_tokens", out.get("output_tokens"))
        msg = out.get("message") or {}
        self.set("secqa.tool_calls", len(msg.get("tool_calls") or []))
        if os.environ.get("SECQA_TRACE_CONTENT") == "1":
            self.set("gen_ai.output.messages", [msg])


@contextmanager
def span(name, **attrs):
    """A plain span (a question, a pipeline stage). Yields an object with .set(key, value)."""
    tracer = _setup()
    if tracer is None:
        yield _Span(None)
        return
    with tracer.start_as_current_span(name) as s:
        wrapped = _Span(s)
        for k, v in attrs.items():
            wrapped.set(k, v)
        yield wrapped


@contextmanager
def llm_span(role, model, backend, messages):
    """A model-call span with GenAI semantic-convention attributes."""
    with span(f"chat {model}", **{"gen_ai.operation.name": "chat", "gen_ai.request.model": model,
                                  "gen_ai.provider.name": backend, "gen_ai.request.temperature": 0,
                                  "secqa.role": role}) as s:
        if os.environ.get("SECQA_TRACE_CONTENT") == "1":
            s.set("gen_ai.input.messages", messages)
        yield s
