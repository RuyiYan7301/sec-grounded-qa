"""v0.4 2c re-measurement, part 2a': the data layer with the fixed engine, on a fresh accuracy sample
(docs/v0.4-2c-plan.md, "Re-measurement").

    python -m secqa.evaluation.v4.remeasure_2c cells     # fixed engine over new filers -> results/v0.4/accuracy_2c/cells.jsonl
    python -m secqa.evaluation.v4.remeasure_2c sample    # 150 answer cells (seed 2607) + 50 not_reported (seed 2620)
    python -m secqa.evaluation.v4.remeasure_2c packets   # review packets, same format as 2a
    python -m secqa.evaluation.v4.remeasure_2c tally     # after the reviews -> tally.json

    v0.5 (docs/v0.5-datalayer-plan.md): add `--v05` to any command -> results/v0.5/accuracy, seeds 2621/2622,
    excluding the 2a and 2a' samples.

Cells come from `execute.resolve_value` (the engine path, so fixes 1-5 apply: fiscal-year label offsets,
submissions pagination, the two scope warnings and the derived long-term debt total). Every cell of the first
2a samples is excluded, matched on (ticker, metric, raw fiscal-year label) so that the relabelled filers
(HD, LOW, JNJ) cannot re-enter under a new label. Quotas, packet format and reviewer instructions are those
of 2a; the one addition is a line on derived_sum cells saying the value is the sum of two printed parts,
because 2a had no such cells.
"""
import json
import random
import sys
from collections import Counter, defaultdict
from datetime import date

from ... import config, edgar, facts, ontology, universe
from ...engine import execute, resolve
from . import sample_cells as sc
from . import tally_cells
from .coverage import YEARS, _pages

ROOT = config.REPO_ROOT / "results" / "v0.4"
OUT = ROOT / "accuracy_2c"
FIRST = [ROOT / "accuracy" / "sample.json"]
SEED_ANSWER, SEED_NR = 2607, 2620
PLAN = "docs/v0.4-2c-plan.md, re-measurement 2a'"
ANSWER = ("resolved", "fallback_with_warning", "derived_sum")


def _tenks(ticker, fye):
    """10-Ks before the snapshot: accession -> (report date, fixed label, raw label)."""
    out = {}
    for r in _pages(ticker):
        for i, form in enumerate(r["form"]):
            if form == "10-K" and r["reportDate"][i] and r["filingDate"][i] <= config.SNAPSHOT:
                end = date.fromisoformat(r["reportDate"][i])
                out[r["accessionNumber"][i]] = (r["reportDate"][i], facts.fiscal_year(end, fye, ticker),
                                                facts.fiscal_year(end, fye))
    return out


def cells():
    onto = ontology.load()
    filers = universe.filers()
    edgar.FILERS.update({t: c for t, c in filers.items() if t not in edgar.FILERS})
    OUT.mkdir(parents=True, exist_ok=True)
    labels, n = {}, Counter()
    with open(OUT / "cells.jsonl", "w", encoding="utf-8") as f:
        for t in filers:
            if t in universe.ORIGINAL:
                continue
            store = facts.Store([t])
            fye = store.meta[t]["fiscal_year_end"]
            tenks = _tenks(t, fye)
            labels[t] = [{"accession": a, "report_date": d, "fy": fy, "raw_fy": raw}
                         for a, (d, fy, raw) in sorted(tenks.items(), key=lambda kv: kv[1][0])]
            raw_of = {fy: raw for _, fy, raw in tenks.values()}
            src = resolve.SnapshotSource(store)
            for mid in onto["metrics"]:
                for y in YEARS:
                    if y not in raw_of:
                        row = {"ticker": t, "metric": mid, "fy": y, "status": "no_10k"}
                    else:
                        r = execute.resolve_value(src, onto, t, mid, y)
                        c = r["cells"][0] if r["cells"] else {}
                        row = {"ticker": t, "metric": mid, "fy": y, "raw_fy": raw_of[y], "status": r["status"],
                               "concept": "+".join(x["concept"] for x in r["cells"]) or None, "use": c.get("use"),
                               "value": r["value"], "unit": c.get("unit"), "period_end": c.get("period_end"),
                               "accession": c.get("accession"),
                               "parts": [x["value"] for x in r["cells"]] if r["status"] == "derived_sum" else None,
                               "warnings": [w["code"] for w in r["warnings"]]}
                    row["original"] = False
                    f.write(json.dumps(row) + "\n")
                    n[row["status"]] += 1
            print(f"{t:6s} FYE {fye}  10-Ks {len(tenks)}", flush=True)
    (OUT / "labels.json").write_text(json.dumps(labels, indent=1), encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps({"snapshot": config.SNAPSHOT, "counts": dict(n)}, indent=1),
                                      encoding="utf-8")
    print(dict(n))


def _first_keys():
    """(ticker, metric, raw label) of every earlier-sample cell (2a items carry the raw label as fy)."""
    return {(c["ticker"], c["metric"], c.get("raw_fy", c["fy"]))
            for f in FIRST for c in json.loads(f.read_text(encoding="utf-8"))["items"]}


def sample():
    first = _first_keys()
    rows = [json.loads(x) for x in (OUT / "cells.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    pool = sorted((c for c in rows if c["status"] != "no_10k" and (c["ticker"], c["metric"], c["raw_fy"]) not in first),
                  key=sc._key)
    by_metric = defaultdict(list)
    for c in pool:
        if c["status"] in ANSWER:
            by_metric[c["metric"]].append(c)
    metrics = sorted(by_metric)
    total = sum(len(v) for v in by_metric.values())
    rest = sc.N_ANSWER - sc.MIN_PER_METRIC * len(metrics)
    exact = {m: rest * len(by_metric[m]) / total for m in metrics}
    quota = {m: sc.MIN_PER_METRIC + int(exact[m]) for m in metrics}
    for m in sorted(metrics, key=lambda m: (-(exact[m] - int(exact[m])), m))[:sc.N_ANSWER - sum(quota.values())]:
        quota[m] += 1
    rng = random.Random(SEED_ANSWER)
    answer = [c for m in metrics for c in rng.sample(by_metric[m], quota[m])]
    nr_pool = [c for c in pool if c["status"] == "not_reported"]
    not_reported = random.Random(SEED_NR).sample(nr_pool, sc.N_NOT_REPORTED)
    items = [{"id": f"A{i:03d}", "kind": "answer", **c} for i, c in enumerate(answer, 1)]
    items += [{"id": f"N{i:03d}", "kind": "not_reported", **c} for i, c in enumerate(not_reported, 1)]
    doc = {"plan": PLAN, "seeds": {"answer": SEED_ANSWER, "not_reported": SEED_NR},
           "excluded_first_sample_cells": len(first), "quota": quota,
           "pool": {"answer": total, "not_reported": len(nr_pool)},
           "status_counts": dict(Counter(c["status"] for c in answer)), "items": items}
    (OUT / "sample.json").write_text(json.dumps(doc, indent=1), encoding="utf-8")
    print(f"{len(answer)} answer cells {doc['status_counts']}, {len(not_reported)} not_reported; quota {quota}")


def packets():
    """2a's packet builder pointed at this directory and the fixed labels; derived_sum cells get one extra line."""
    labels = json.loads((OUT / "labels.json").read_text(encoding="utf-8"))
    items = json.loads((OUT / "sample.json").read_text(encoding="utf-8"))["items"]
    sc.packets(out=OUT, labels={t: {"tenks": [{"accession": k["accession"], "engine_fy": k["fy"]} for k in v]}
                                for t, v in labels.items()})
    derived = {it["id"]: it for it in items if it["status"] == "derived_sum"}
    if derived:
        for p in sorted(OUT.glob("packet_*.md")):
            text = p.read_text(encoding="utf-8")
            for i, it in derived.items():
                a, b = it["parts"]
                text = text.replace(
                    f"## {i}\n",
                    f"## {i}\nNote: the system reports this value as the sum of two figures it read: "
                    f"long-term debt, noncurrent portion {a:,} + current portion {b:,} {it['unit']}.\n", 1)
            p.write_text(text, encoding="utf-8")
    print(f"packets written; {len(derived)} derived_sum cells annotated")


def tally():
    tally_cells.DIR = OUT
    tally_cells.run()
    t = json.loads((OUT / "tally.json").read_text(encoding="utf-8"))
    items = {it["id"]: it for it in json.loads((OUT / "sample.json").read_text(encoding="utf-8"))["items"]}
    for e in t["errors"]:
        e["engine_status"], e["engine_warnings"] = items[e["id"]]["status"], items[e["id"]]["warnings"]
    t["errors_flagged"] = sum(bool(e["engine_warnings"]) or e["engine_status"] != "resolved" for e in t["errors"])
    (OUT / "tally.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
    print("errors flagged by a warning or a fallback/derived status:", t["errors_flagged"], "of", len(t["errors"]))


if __name__ == "__main__":
    if "--v05" in sys.argv:
        OUT = config.REPO_ROOT / "results" / "v0.5" / "accuracy"
        FIRST = [ROOT / "accuracy" / "sample.json", ROOT / "accuracy_2c" / "sample.json"]
        SEED_ANSWER, SEED_NR = 2621, 2622
        PLAN = "docs/v0.5-datalayer-plan.md, re-measurement"
    {"cells": cells, "sample": sample, "packets": packets, "tally": tally}[sys.argv[1]]()
