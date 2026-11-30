"""v0.5 company guard, fresh test (docs/v0.5-company-guard-plan.md).

    python -m secqa.evaluation.v4.guard_test build      # -> data/eval/v0.5/guard_fresh.json (seeds 2623-2625)
    python -m secqa.evaluation.v4.guard_test guard      # guard on U, C, M and on the t1-t3 questions
    python -m secqa.evaluation.v4.guard_test baseline   # frozen 8B planner without the guard on U and M

Names come from Wikipedia's S&P 500 list (data/eval/external/sp500_names.json), not from the SEC titles the
guard indexes.
"""
import json
import random
import sys

from ... import config, universe
from ...engine import company_guard, llm
from ...engine import plan as planmod
from .run_step2 import ANSWERABLE, SETS
from .run_step2 import load as load_set

OUT_SET = config.EVAL_DIR / "v0.5" / "guard_fresh.json"
SECOND = "--second" in sys.argv          # v0.5.1: second fresh test, seeds 2626-2628, first-test companies excluded
THIRD = "--third" in sys.argv            # v0.5.2: third fresh test, seeds 2629-2631, first two tests' companies excluded
if SECOND:
    OUT_SET = config.EVAL_DIR / "v0.5" / "guard_fresh2.json"
if THIRD:
    OUT_SET = config.EVAL_DIR / "v0.5" / "guard_fresh3.json"
OUT = config.REPO_ROOT / "results" / "v0.5" / "company_guard"
SINGLE = ["What was {name}'s total revenue in fiscal {y}?",
          "How much did {name} spend on research and development in FY{y}?",
          "What was {name}'s net income in {y}?",
          "By how much did {name}'s operating income change from fiscal {p} to fiscal {y}?",
          "What were {name}'s total assets at the end of FY{y}?"]
PAIR = "Compare the revenue of {a} and {b} in fiscal {y}."
SAME_COMPANY = {"GOOG": "GOOGL"}


def _covered():
    return set(json.loads(universe.MANIFEST.read_text(encoding="utf-8"))["filers"])


def _q(rng, name):
    y = rng.randint(2020, 2024)
    return rng.choice(SINGLE).format(name=name, y=y, p=y - 1)


def build():
    sp = json.loads((config.REPO_ROOT / "data" / "eval" / "external" / "sp500_names.json").read_text(encoding="utf-8"))["items"]
    cov = _covered()
    rows = {}
    for r in sp:                                           # one row per company (dual classes collapse)
        rows.setdefault(SAME_COMPANY.get(r["ticker"], r["ticker"]), r["name"])
    unc = sorted(t for t in rows if t not in cov)
    inc = sorted(t for t in rows if t in cov)
    seeds = (2629, 2630, 2631) if THIRD else (2626, 2627, 2628) if SECOND else (2623, 2624, 2625)
    if SECOND or THIRD:                          # uncovered companies of earlier fresh tests are excluded
        earlier = ["guard_fresh.json"] + (["guard_fresh2.json"] if THIRD else [])
        used = {t for f in earlier
                for it in json.loads((config.EVAL_DIR / "v0.5" / f).read_text(encoding="utf-8"))["items"]
                for t in it["tickers"]}
        unc = [t for t in unc if t not in used]
        # covered companies are not excluded: only 35 of 85 were unused, fewer than the 40 needed
    items = []
    rng = random.Random(seeds[0])
    for t in rng.sample(unc, 60):
        items.append({"id": f"U{len(items) + 1:03d}", "set": "U", "tickers": [t], "question": _q(rng, rows[t])})
    rng = random.Random(seeds[1])
    for t in rng.sample(inc, 40):
        items.append({"id": f"C{len(items) - 59:03d}", "set": "C", "tickers": [t], "question": _q(rng, rows[t])})
    rng = random.Random(seeds[2])
    for k in range(20):
        a, b = rng.choice(inc), rng.choice(unc)
        if rng.random() < 0.5:
            a, b = b, a
        items.append({"id": f"M{k + 1:03d}", "set": "M", "tickers": [a, b],
                      "question": PAIR.format(a=rows[a], b=rows[b], y=rng.randint(2020, 2024))})
    OUT_SET.parent.mkdir(parents=True, exist_ok=True)
    OUT_SET.write_text(json.dumps({"plan": "docs/v0.5-company-guard-plan.md", "seeds": list(seeds),
                                   "covered_in_sp500": len(inc), "uncovered_in_sp500": len(unc), "items": items},
                                  indent=1, ensure_ascii=False), encoding="utf-8")
    print(len(items), "items;", len(inc), "covered and", len(unc), "uncovered S&P 500 companies")


def guard():
    cov = sorted(_covered())
    items = json.loads(OUT_SET.read_text(encoding="utf-8"))["items"]
    res = {"U": [0, 0, []], "M": [0, 0, []], "C": [0, 0, []]}
    for it in items:
        r = company_guard.check(it["question"], cov)
        g = res[it["set"]]
        g[1] += 1
        refused = r is not None
        g[0] += refused if it["set"] in ("U", "M") else (not refused)
        if (it["set"] in ("U", "M")) != refused:
            g[2].append({"id": it["id"], "question": it["question"], "guard": r})
    false_ref = {}
    for s in SETS:
        qs = load_set(s)
        hits = [{"id": it["id"], "question": it["question"], "gold_outcome": it["gold_outcome"], "guard": r}
                for it in qs if (r := company_guard.check(it["question"], cov))]
        bad = [h for h in hits if h["gold_outcome"] in ANSWERABLE]          # a refusal of an answerable item
        false_ref[s] = {"items": len(qs), "refused": len(bad), "list": bad,
                        "refused_where_gold_refuses": [h for h in hits if h["gold_outcome"] not in ANSWERABLE]}
    out = {"refused_U": res["U"][:2], "refused_M": res["M"][:2], "passed_C": res["C"][:2],
           "misses": res["U"][2] + res["M"][2], "false_refusals_C": res["C"][2], "test_sets": false_ref}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / ("guard_third.json" if THIRD else "guard_second.json" if SECOND else "guard.json")).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("misses", "false_refusals_C", "test_sets")}),
          {s: [v["refused"], v["items"]] for s, v in false_ref.items()})
    for m in out["misses"] + out["false_refusals_C"]:
        print("CHECK", m["id"], m["question"], m["guard"] and m["guard"]["companies"])
    for s, v in false_ref.items():
        for m in v["list"]:
            print("FALSE_REFUSAL", s, m["id"], m["question"], m["guard"]["companies"])
        for m in v["refused_where_gold_refuses"]:
            print("REFUSED_GOLD_REFUSES", s, m["id"], m["gold_outcome"], m["question"], m["guard"]["companies"])


def baseline():
    universe.activate()
    items = [it for it in json.loads(OUT_SET.read_text(encoding="utf-8"))["items"] if it["set"] in ("U", "M")]
    rows = []
    for k, it in enumerate(items, 1):
        p = planmod.make_plan(it["question"], llm.CallLog())["plan"]
        kind = ("invalid" if p is None else "refused" if "refuse" in p else "answered")   # covered tickers only
        rows.append({"id": it["id"], "question": it["question"], "named": it["tickers"], "plan": p, "outcome": kind})
        print(k, it["id"], kind, (p or {}).get("companies"), flush=True)
    summary = {s: {o: sum(r["outcome"] == o and r["id"][0] == s for r in rows)
                   for o in ("refused", "answered", "invalid")} for s in ("U", "M")}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "baseline_no_guard.json").write_text(json.dumps({"summary": summary, "items": rows}, indent=1,
                                                           ensure_ascii=False, default=str), encoding="utf-8")
    print(json.dumps(summary))


if __name__ == "__main__":
    {"build": build, "guard": guard, "baseline": baseline}[sys.argv[1]]()
