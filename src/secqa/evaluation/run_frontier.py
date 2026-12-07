"""Frontier-model baselines on the v0.2 Part A questions, scored by the frozen scorer.

Arms:
  own      the v0.1 tool-calling agent (frozen code, verify mode) with a frontier model in place of qwen3:8b:
           same tools, same prompts, same evidence adapter as the v0.1 arm (run_v01.evidence_from_trace)
  closed   the model alone, no tools and no data: an answer from what it learned in training (memory probe)
  native   the model with the same data tools plus a calculator and a prompt of its own, no v0.1 verify gate
           (frontier_native.py): the fair setup for the frontier model

    SECQA_BACKEND=anthropic python -m secqa.evaluation.run_frontier --arm own --model claude-sonnet-5-5 --split dev --limit 10
    # writes results/<split>/frontier/run_<arm>_<model>_<UTC>.json, never over an earlier file
    python -m secqa.evaluation.run_frontier --retry-errors results/test/frontier/run_own_..._.json
    # re-runs only the items that ended in a provider error (e.g. the account ran out of credit) and writes a
    # new file with the earlier items kept as they were; the run record names the file it completes

The model also serves as the agent's own judge (concept and support checks), as qwen3:8b does in the v0.1 arm.
Gold is the 2026-10-16 snapshot; a model answering from memory may give a figure that was later restated.
"""
import argparse
import datetime
import json
import time
from collections import Counter

from .. import agent, backends, config
from . import frontier_native
from .run_v01 import commit, evidence_from_trace, scorer_ontology
from .v2 import score as scorer

OUT = config.REPO_ROOT / "results"
CLOSED_SYSTEM = ("Answer the question about a company's annual 10-K figures from your own knowledge. Give the figure "
                 "with its unit and fiscal year. If you do not know it, say so instead of guessing.")


def items_for(split, limit=None):
    items = json.loads((config.EVAL_DIR / "v0.2" / f"qa_{split}.json").read_text(encoding="utf-8"))
    if limit and limit < len(items):     # spread over the file (it is ordered by layer), deterministic
        step = len(items) / limit
        items = [items[int(i * step)] for i in range(limit)]
    return items


def ask_closed(question, model):
    t0 = time.perf_counter()
    out = backends.complete(model, [{"role": "system", "content": CLOSED_SYSTEM}, {"role": "user", "content": question}],
                            role="closed")
    return {"answer": out["message"].get("content", ""), "trace": [], "latency_s": round(time.perf_counter() - t0, 2),
            "tokens_in": out["prompt_tokens"] or 0, "tokens_out": out["output_tokens"] or 0, "llm_calls": 1}


def run(arm, model, split, limit=None, retry_from=None):
    if backends.backend() == "ollama":
        raise SystemExit("Set SECQA_BACKEND to anthropic or openai: this harness is for hosted models.")
    backends.install_agent_backend()
    items = items_for(split, limit)
    kept = {}
    if retry_from:
        prev = json.loads(open(retry_from, encoding="utf-8").read())
        kept = {r["id"]: r for r in prev["items"] if not r.get("error")}
    started = datetime.datetime.now(datetime.timezone.utc)
    rows = []
    for it in items:                                   # production pass: no gold, no scorer
        if it["id"] in kept:
            rows.append({k: v for k, v in kept[it["id"]].items() if k != "score"})
            continue
        try:
            if arm == "own":
                out = agent.ask(it["question"], model=model, arm="verify")
            elif arm == "native":
                out = frontier_native.ask(it["question"], model)
            else:
                out = ask_closed(it["question"], model)
            err = None
        except Exception as e:                         # a provider error is recorded, not retried silently
            out, err = {"answer": "", "trace": []}, f"{type(e).__name__}: {e}"
        rows.append({"id": it["id"], "question": it["question"], "answer": out["answer"], "trace": out.get("trace"),
                     "latency_s": out.get("latency_s"), "tokens_in": out.get("tokens_in") or 0,
                     "tokens_out": out.get("tokens_out") or 0, "llm_calls": out.get("llm_calls"), "error": err,
                     "cost_usd": backends.cost_usd(model, out.get("tokens_in") or 0, out.get("tokens_out") or 0)})
        print(f"{it['id']}: {len(rows)}/{len(items)}", "error" if err else "", flush=True)
    gold, alts = scorer.load_gold(split)               # scoring pass
    o = scorer_ontology()
    for row in rows:
        rec = {"id": row["id"], "system": f"frontier-{arm}", "answer": row["answer"],
               "evidence": evidence_from_trace(row["trace"]), "plan": None, "result": None}
        s = scorer.score_item(gold[row["id"]], rec, alts.get(row["id"]), o)
        row["score"] = {k: v for k, v in s.items() if k != "detail"} | {"detail": s["detail"]}
    costs = [r["cost_usd"] for r in rows if r["cost_usd"] is not None]
    summary = {"items": len(rows), "final_correct": sum(r["score"]["final_correct"] for r in rows),
               "errors": sum(bool(r["error"]) for r in rows),
               "by_layer": {k: {"n": n, "final_correct": sum(r["score"]["final_correct"] for r in rows
                                                              if r["score"]["layer"] == k)}
                            for k, n in Counter(r["score"]["layer"] for r in rows).items()},
               "evidence_complete": sum(bool(r["score"]["evidence_complete"]) for r in rows),
               "tokens_in": sum(r["tokens_in"] for r in rows), "tokens_out": sum(r["tokens_out"] for r in rows),
               "cost_usd": round(sum(costs), 4) if costs else None,
               "seconds_total": round(sum(r["latency_s"] or 0 for r in rows), 1)}
    info = {"system": f"frontier-{arm}", "arm": arm, "model": model, "backend": backends.describe(), "split": split,
            "limit": limit, "started_utc": started.isoformat(timespec="seconds"), "commit": commit(),
            "scorer_version": scorer.V, "completes": str(retry_from) if retry_from else None,
            "items_rerun": len(items) - len(kept)}
    d = OUT / split / "frontier"
    d.mkdir(parents=True, exist_ok=True)
    path = d / f"run_{arm}_{model.replace(':', '-').replace('/', '-')}_{started.strftime('%Y%m%dT%H%M%SZ')}.json"
    path.write_text(json.dumps({"run": info, "summary": summary, "items": rows}, indent=1, default=str) + "\n",
                    encoding="utf-8", newline="\n")
    print(path.name)
    print(json.dumps(summary, indent=1))
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--arm", choices=["own", "closed", "native"])
    ap.add_argument("--model")
    ap.add_argument("--retry-errors", metavar="RUN", help="re-run only the errored items of an earlier run")
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--limit", type=int, help="spread sample of N questions (pilot runs)")
    a = ap.parse_args(argv)
    if a.retry_errors:
        info = json.loads(open(a.retry_errors, encoding="utf-8").read())["run"]
        run(info["arm"], info["model"], info["split"], info["limit"], retry_from=a.retry_errors)
    elif a.arm and a.model:
        run(a.arm, a.model, a.split, a.limit)
    else:
        ap.error("give --arm and --model, or --retry-errors")


if __name__ == "__main__":
    main()
