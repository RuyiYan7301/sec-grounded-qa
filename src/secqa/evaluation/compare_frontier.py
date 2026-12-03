"""Frontier baseline vs the frozen test runs (docs/frontier-baseline.md), plus the blind adjudication sheet.

    python -m secqa.evaluation.compare_frontier FOWN_RUN FCLOSED_RUN
    # writes results/test/frontier/comparison_<UTC>.json
    #        results/test/frontier/adjudication_<UTC>.csv       (to fill in: no system names)
    #        results/test/frontier/adjudication_<UTC>_key.json  (which answer is which; open after filling in)

Headline: the frozen scorer's final_correct, with exact McNemar against the typed engine (T) and the v0.1 agent
(A). The sheet lists every question where F-own and T disagree under the strict scorer, the two answers in a
random order labelled X and Y.
"""
import csv
import datetime
import json
import random
import sys

from .. import config
from .compare_test import mcnemar_exact

T_RUN = "results/test/pipeline/run_61b72567_20261116T174624Z.json"
A_RUN = "results/test/v01/run_20261116T194148Z.json"
OUT = config.REPO_ROOT / "results" / "test" / "frontier"


def load(p):
    d = json.loads((config.REPO_ROOT / p).read_text(encoding="utf-8")) if not str(p).startswith(("/", "C:")) \
        else json.loads(open(p, encoding="utf-8").read())
    return d, {r["id"]: r for r in d["items"]}


def answer_of(row):
    return row.get("answer") if "answer" in row else (row.get("render") or {}).get("answer", "")


def paired(x, y, ids):
    b = sum(1 for i in ids if x[i]["score"]["final_correct"] and not y[i]["score"]["final_correct"])
    c = sum(1 for i in ids if y[i]["score"]["final_correct"] and not x[i]["score"]["final_correct"])
    return {"only_first": b, "only_second": c, "mcnemar_exact_p": mcnemar_exact(b, c)}


def main(fown_path, fclosed_path, seed=20261203):
    runs = {"T": load(T_RUN), "A": load(A_RUN), "F-own": load(fown_path), "F-closed": load(fclosed_path)}
    ids = sorted(runs["T"][1])
    for name, (_, rows) in runs.items():
        assert set(rows) == set(ids), f"{name} does not cover the 160 test questions"
    out = {"inputs": {"T": T_RUN, "A": A_RUN, "F-own": str(fown_path), "F-closed": str(fclosed_path)},
           "correct": {k: sum(bool(r[i]["score"]["final_correct"]) for i in ids) for k, (_, r) in runs.items()},
           "paired": {"F-own_vs_T": paired(runs["F-own"][1], runs["T"][1], ids),
                      "F-own_vs_A": paired(runs["F-own"][1], runs["A"][1], ids),
                      "F-closed_vs_F-own": paired(runs["F-closed"][1], runs["F-own"][1], ids)},
           "by_layer": {}, "cost_usd": {k: runs[k][0]["summary"].get("cost_usd") for k in ("F-own", "F-closed")},
           "errors": {k: runs[k][0]["summary"].get("errors") for k in ("F-own", "F-closed")}}
    layers = sorted({runs["T"][1][i]["score"]["layer"] for i in ids})
    for L in layers:
        sub = [i for i in ids if runs["T"][1][i]["score"]["layer"] == L]
        out["by_layer"][L] = {"n": len(sub)} | {k: sum(bool(r[i]["score"]["final_correct"]) for i in sub)
                                                 for k, (_, r) in runs.items()}
    gold = {it["id"]: it for it in json.loads((config.EVAL_DIR / "v0.2" / "qa_test.json").read_text(encoding="utf-8"))}
    disagree = [i for i in ids if bool(runs["F-own"][1][i]["score"]["final_correct"])
                != bool(runs["T"][1][i]["score"]["final_correct"])]
    out["adjudication_items"] = len(disagree)
    rng = random.Random(seed)
    rng.shuffle(disagree)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    OUT.mkdir(parents=True, exist_ok=True)
    key = {}
    with open(OUT / f"adjudication_{stamp}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "question", "gold_outcome", "gold_value", "tolerance", "answer_X", "answer_Y",
                    "X_correct (y/n)", "Y_correct (y/n)", "note"])
        for n, i in enumerate(disagree, 1):
            pair = [("T", answer_of(runs["T"][1][i])), ("F-own", answer_of(runs["F-own"][1][i]))]
            rng.shuffle(pair)
            key[n] = {"id": i, "X": pair[0][0], "Y": pair[1][0]}
            g = gold[i]
            w.writerow([n, g["question"], g["gold_outcome"], json.dumps(g.get("gold_result")),
                        json.dumps(g.get("tolerance")), pair[0][1], pair[1][1], "", "", ""])
    (OUT / f"adjudication_{stamp}_key.json").write_text(json.dumps(key, indent=1) + "\n", encoding="utf-8")
    path = OUT / f"comparison_{stamp}.json"
    path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(path.name)
    print(json.dumps({k: out[k] for k in ("correct", "paired", "by_layer", "cost_usd", "errors", "adjudication_items")},
                     indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:3])
