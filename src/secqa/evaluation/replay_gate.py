"""Evaluation replay gate: re-execute the frozen test run's plans with the current engine, no model needed.

The frozen v0.2 test run stored the plan the model wrote for each of the 160 questions. Re-executing those
plans with today's deterministic engine (concept resolution, fiscal periods, restatements, arithmetic,
warnings) and checking each result against the gold shows whether a code change moved any answer. Every item
whose verdict differs from the frozen run must be listed, with its cause, in
data/eval/replay/expected_changes.json; tests/test_eval_replay.py fails otherwise. In CI it runs on
tests/fixtures/replay (the benchmark filers' ontology concepts, 2.3 MB).

What it does not check: the planner and renderer (model calls). Their outputs are taken as stored.

    python -m secqa.evaluation.replay_gate            # uses the configured data directory
"""
import argparse
import json

import yaml

from .. import config
from ..engine import execute, resolve
from ..facts import Store
from .run_v2 import execution_correct

FROZEN_RUN = "results/test/pipeline/run_61b72567_20261116T174624Z.json"
QUESTIONS = "data/eval/v0.2/qa_test.json"
EXPECTED = "data/eval/replay/expected_changes.json"


def replay(root=None):
    """{"correct", "frozen_correct", "n", "changes": {id: {"frozen", "now", "outcome", "warnings"}}}"""
    root = root or config.REPO_ROOT
    items = {i["id"]: i for i in json.loads((root / QUESTIONS).read_text(encoding="utf-8"))}
    run = json.loads((root / FROZEN_RUN).read_text(encoding="utf-8"))["items"]
    onto = yaml.safe_load((root / "data" / "metric_ontology.yaml").read_text(encoding="utf-8"))
    src = resolve.SnapshotSource(Store())
    correct, changes = 0, {}
    for row in run:
        it, p = items[row["id"]], row["plan"]
        if p["status"] == "valid":
            r = execute.execute(p["plan"], it["question"], src, onto)
        else:
            r = {"outcome": "invalid_plan", "warnings": []}
        ok = execution_correct(it, r)
        correct += ok
        if ok != bool(row["execution_correct"]):
            changes[row["id"]] = {"frozen": bool(row["execution_correct"]), "now": ok, "outcome": r.get("outcome"),
                                  "warnings": [w["code"] for w in r.get("warnings", [])]}
    return {"n": len(run), "correct": correct, "frozen_correct": sum(bool(r["execution_correct"]) for r in run),
            "changes": changes}


def expected(root=None):
    root = root or config.REPO_ROOT
    return json.loads((root / EXPECTED).read_text(encoding="utf-8"))["changes"]


def main(argv=None):
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args(argv)
    r, exp = replay(), expected()
    print(f"execution correct: {r['correct']}/{r['n']} now, {r['frozen_correct']}/{r['n']} in the frozen run")
    unlisted = {k: v for k, v in r["changes"].items() if exp.get(k, {}).get("now") != v["now"]}
    for k, v in r["changes"].items():
        print(f"  {k}: {v['frozen']} -> {v['now']} ({v['outcome']})", "" if k in exp else "  NOT LISTED")
    stale = sorted(set(exp) - set(r["changes"]))
    for k in stale:
        print(f"  {k}: listed in {EXPECTED} but no longer differs")
    return 1 if unlisted or stale else 0


if __name__ == "__main__":
    raise SystemExit(main())
