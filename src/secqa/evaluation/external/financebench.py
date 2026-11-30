"""FinanceBench (Patronus AI) through the typed engine: in-scope accuracy and refusals on the rest.

    python -m secqa.evaluation.external.financebench run   <path to financebench_merged.jsonl>
    python -m secqa.evaluation.external.financebench score

Protocol: docs/external-financebench.md. The dataset (CC-BY-NC-4.0) is read from a local copy and not
redistributed; data/eval/external/financebench_scope.json holds only ids and the scope decided from question
text before any run. Every question goes through the same path as arm T: the frozen qwen3:8b planner with
the v0.4 prompt (85 companies), the engine at the current commit, the 8B renderer.
"""
import json
import sys
import time

from ... import config, universe
from ...engine import execute, llm, render
from ...engine import plan as planmod
from ..run_v01 import commit
from ..run_v2 import scorer_result
from ..v4.run_2b import Stores
from ..v4.run_step2 import ontology

SCOPE = config.REPO_ROOT / "data" / "eval" / "external" / "financebench_scope.json"
OUT = config.REPO_ROOT / "results" / "external" / "financebench"
REFUSED = {"out_of_ontology", "unsupported", "out_of_range", "unsupported_operation", "invalid_plan",
           "not_reported", "ambiguous_year", "ambiguous_concept", "not_meaningful"}


def run(path):
    universe.activate()
    qs = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            qs[row["financebench_id"]] = row
    scope = json.loads(SCOPE.read_text(encoding="utf-8"))["items"]
    o, stores, rows = ontology(), Stores(), []
    for k, s in enumerate(scope, 1):
        q = qs[s["id"]]["question"]
        log = llm.CallLog()
        t0 = time.perf_counter()
        p = planmod.make_plan(q, log)
        plan = p["plan"]
        if plan is None:
            r, ans = {"outcome": "invalid_plan"}, ""
        else:
            src = None if "refuse" in plan else stores.source(plan.get("companies") or [])
            try:
                r = execute.execute(plan, q, src, o)
            except Exception as e:                       # noqa: BLE001
                r = {"outcome": "executor_error", "error": repr(e)}
            ans = "" if r["outcome"] == "executor_error" else render.render(q, plan, r, log)["answer"]
        rows.append({"id": s["id"], "scope": s["scope"], "plan": plan, "outcome": r.get("outcome"),
                     "intent": r.get("intent"), "result": scorer_result(r) if r.get("outcome") == "answer" else None,
                     "warnings": [w.get("code") for w in r.get("warnings") or []], "answer": ans,
                     "seconds": round(time.perf_counter() - t0, 2)})
        print(k, s["id"], s["scope"], r.get("outcome"), rows[-1]["seconds"], flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "run.json").write_text(json.dumps({"commit": commit(), "model": config.DEFAULT_MODEL, "items": rows},
                                             indent=1, default=str), encoding="utf-8")


def _close(v, s):
    tol, e = s["tolerance"], s["expected_value"]
    cands = [v] + ([v * 100] if s["unit"] == "percent" else [])        # ratio as a fraction or a percent
    if tol["kind"] == "relative":
        return any(abs(c - e) <= tol["rel"] * abs(e) for c in cands)
    return any(abs(c - e) <= tol["abs"] for c in cands)


def score():
    scope = {s["id"]: s for s in json.loads(SCOPE.read_text(encoding="utf-8"))["items"]}
    rows = json.loads((OUT / "run.json").read_text(encoding="utf-8"))["items"]
    out = {"in_scope": [], "numeric_out_of_scope": {"refused": 0, "answered": []},
           "other_out_of_scope": {"refused": 0, "answered": []}}
    for r in rows:
        s = scope[r["id"]]
        if s["scope"] == "in_scope":
            v = (r["result"] or {}).get("val")
            out["in_scope"].append({"id": r["id"], "outcome": r["outcome"], "value": v, "expected": s["expected_value"],
                                    "correct": r["outcome"] == "answer" and v is not None and _close(v, s)})
        else:
            g = out[s["scope"]]
            if r["outcome"] in REFUSED:
                g["refused"] += 1
            else:
                g["answered"].append({"id": r["id"], "outcome": r["outcome"], "intent": r["intent"],
                                      "result": r["result"], "plan": r["plan"]})
    summary = {"in_scope_correct": [sum(x["correct"] for x in out["in_scope"]), len(out["in_scope"])]}
    for g in ("numeric_out_of_scope", "other_out_of_scope"):
        n = out[g]["refused"] + len(out[g]["answered"])
        summary[f"{g}_refused"] = [out[g]["refused"], n]
    (OUT / "score.json").write_text(json.dumps({"summary": summary, **out}, indent=1, default=str), encoding="utf-8")
    print(json.dumps(summary))
    for x in out["in_scope"]:
        print("IN", x)
    for g in ("numeric_out_of_scope", "other_out_of_scope"):
        for x in out[g]["answered"]:
            print("ANSWERED", g, x["id"], x["outcome"], x["intent"], x["result"], json.dumps(x["plan"])[:200])


if __name__ == "__main__":
    {"run": lambda: run(sys.argv[2]), "score": score}[sys.argv[1]]()
