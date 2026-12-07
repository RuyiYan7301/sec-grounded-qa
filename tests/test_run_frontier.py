import json

from secqa import agent, backends
from secqa.evaluation import run_frontier


def test_retry_reruns_only_errored_items(tmp_path, monkeypatch):
    monkeypatch.setenv("SECQA_BACKEND", "anthropic")
    monkeypatch.setattr(run_frontier, "OUT", tmp_path)
    monkeypatch.setattr(backends, "install_agent_backend", lambda: None)
    items = run_frontier.items_for("dev", 3)
    prev_rows = [{"id": it["id"], "question": it["question"], "answer": "kept", "trace": [], "latency_s": 1,
                  "tokens_in": 10, "tokens_out": 1, "llm_calls": 1, "cost_usd": 0.0, "error": None} for it in items]
    prev_rows[2] |= {"answer": "", "error": "BadRequestError: credit balance is too low"}
    prev = tmp_path / "prev.json"
    prev.write_text(json.dumps({"run": {"arm": "own", "model": "claude-sonnet-5-5", "split": "dev", "limit": 3},
                                "items": prev_rows}), encoding="utf-8")
    asked = []
    monkeypatch.setattr(agent, "ask", lambda q, **k: asked.append(q) or {
        "answer": "new", "trace": [], "latency_s": 1, "tokens_in": 5, "tokens_out": 1, "llm_calls": 1})
    path = run_frontier.run("own", "claude-sonnet-5-5", "dev", 3, retry_from=prev)
    out = json.loads(path.read_text(encoding="utf-8"))
    assert asked == [items[2]["question"]]
    assert [r["answer"] for r in out["items"]] == ["kept", "kept", "new"]
    assert out["run"]["items_rerun"] == 1 and out["summary"]["errors"] == 0


def test_calculate_is_arithmetic_only():
    from secqa.evaluation.frontier_native import calculate
    assert calculate("(1,250 - 1000) / 1000 * 100")["result"] == 25.0
    assert "error" in calculate("__import__('os').system('x')")
    assert "error" in calculate("1/0")
