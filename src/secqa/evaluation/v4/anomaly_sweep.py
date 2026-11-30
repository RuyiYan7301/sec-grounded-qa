"""Automated anomaly sweep over every filer x metric x fiscal year of the engine's answers.

    python -m secqa.evaluation.v4.anomaly_sweep [out_dir]   # default results/v0.4/anomaly_sweep/{cells.jsonl,flags.json}

Prompted by the silent JNJ R&D error found in the 2c re-measurement (R&D read as 0 for FY2021). Checks need
no reference answers; each flag is a lead for review, not an error count:
  zero            a currency value of exactly 0 where the same filer reports a nonzero value in another year
  jump            a year-over-year ratio above 5 or below 0.2 (both years nonzero, same sign)
  part_gt_total   a part larger than its total in the same fiscal year (cost of revenue, gross profit,
                  operating income or R&D above revenue; diluted shares below basic)
  sign            EPS and net income with opposite signs
"""
import json
import sys
from pathlib import Path
from collections import defaultdict

from ... import config, edgar, facts, ontology, universe
from ...engine import execute, resolve
from .coverage import YEARS

OUT = config.REPO_ROOT / "results" / "v0.4" / "anomaly_sweep"
CURRENCY_ZERO_OK = {"goodwill", "inventory", "long_term_debt"}  # zero is plausible
PARTS = [("cost_of_revenue", "revenue"), ("gross_profit", "revenue"), ("operating_income", "revenue"),
         ("research_and_development", "revenue")]


def cells():
    onto = ontology.load()
    filers = universe.filers()
    edgar.FILERS.update({t: c for t, c in filers.items() if t not in edgar.FILERS})
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for t in filers:
        src = resolve.SnapshotSource(facts.Store([t]))
        for mid in onto["metrics"]:
            for y in YEARS:
                r = execute.resolve_value(src, onto, t, mid, y)
                c = r["cells"][0] if r["cells"] else {}
                rows.append({"ticker": t, "metric": mid, "fy": y, "status": r["status"], "value": r["value"],
                             "concept": "+".join(x["concept"] for x in r["cells"]) or None,
                             "accession": c.get("accession"), "warnings": [w["code"] for w in r["warnings"]]})
        print(t, flush=True)
    with open(OUT / "cells.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    return rows


def flags(rows, onto):
    val = {(r["ticker"], r["metric"], r["fy"]): r for r in rows if r["value"] is not None}
    series = defaultdict(dict)
    for (t, m, y), r in val.items():
        series[(t, m)][y] = r["value"]
    out = []

    def add(kind, t, m, y, detail):
        r = val.get((t, m, y), {})
        out.append({"kind": kind, "ticker": t, "metric": m, "fy": y, "value": r.get("value"),
                    "concept": r.get("concept"), "warnings": r.get("warnings"), "detail": detail})

    for (t, m), s in series.items():
        currency = onto["metrics"][m]["unit_type"] == "currency"
        if currency and m not in CURRENCY_ZERO_OK and any(v == 0 for v in s.values()) and any(v for v in s.values()):
            for y, v in s.items():
                if v == 0:
                    add("zero", t, m, y, "0 while other years are nonzero")
        ys = sorted(s)
        for a, b in zip(ys, ys[1:]):
            if b == a + 1 and s[a] and s[b] and (s[a] > 0) == (s[b] > 0) and m not in ("net_income",):
                q = s[b] / s[a]
                if q > 5 or q < 0.2:
                    add("jump", t, m, b, f"{s[a]:,} -> {s[b]:,} (x{q:.2f})")
    for (t, m, y), r in val.items():
        for part, total in PARTS:
            if m == part and (t, total, y) in val and val[(t, total, y)]["value"] and r["value"] > val[(t, total, y)]["value"]:
                add("part_gt_total", t, m, y, f"{part} {r['value']:,} > {total} {val[(t, total, y)]['value']:,}")
        if m == "weighted_shares_diluted" and (t, "weighted_shares_basic", y) in val:
            b = val[(t, "weighted_shares_basic", y)]["value"]
            if r["value"] < b * 0.999:
                add("part_gt_total", t, m, y, f"diluted {r['value']:,} < basic {b:,}")
        if m == "eps_diluted" and (t, "net_income", y) in val:
            ni = val[(t, "net_income", y)]["value"]
            if ni and r["value"] and (ni > 0) != (r["value"] > 0):
                add("sign", t, m, y, f"EPS {r['value']} vs net income {ni:,}")
    return out


def run():
    onto = ontology.load()
    rows = cells()
    fl = flags(rows, onto)
    by_kind = defaultdict(int)
    for f in fl:
        by_kind[f["kind"]] += 1
    (OUT / "flags.json").write_text(json.dumps({"counts": dict(by_kind), "flags": fl}, indent=1), encoding="utf-8")
    print(dict(by_kind))
    for f in fl:
        print(f["kind"], f["ticker"], f["metric"], f["fy"], f["concept"], f["warnings"], "|", f["detail"])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        OUT = Path(sys.argv[1])
    run()
