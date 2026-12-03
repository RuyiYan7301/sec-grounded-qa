"""Export the frozen v0.2 benchmark run as a per-question table (CSV).

One row per question: the question, the expected outcome, each system's answer, whether the frozen scorer
counted it correct, and a note on why not. It reads committed result files only; nothing is re-run or
re-scored.

    python -m secqa.evaluation.export_table
"""
import argparse
import csv
import json
from pathlib import Path

QUESTIONS = "data/eval/v0.2/qa_test.json"
V02_RUN = "results/test/pipeline/run_61b72567_20261116T174624Z.json"
V01_RUN = "results/test/v01/run_20261116T194148Z.json"
OUT = "results/test/per_question_table.csv"

# Notes on the 15 typed-engine misses, from docs/failure-analysis.md (written after the run, not blind).
V02_NOTES = {
    "A-test-han-022": "engine result right; rendered text has a sign and two unit slips (safety net added later)",
    "A-test-han-025": "not_meaningful outcome right; sentence worded outside the scorer's patterns",
    "A-test-han-040": "planner read plain 'EPS' as basic instead of diluted",
    "A-test-adv-001": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-002": "planner mapped 'total debt' to long-term debt; should have refused",
    "A-test-adv-003": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-004": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-006": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-015": "scope note names ProfitLoss but not that it includes non-controlling interests",
    "A-test-adv-016": "scope note given, not in the scorer's words",
    "A-test-adv-017": "scope note given, not in the scorer's words",
    "A-test-adv-029": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-030": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-032": "refused for the right reason; wording outside the scorer's refusal patterns",
    "A-test-adv-037": "executor refused correctly; wording outside the scorer's refusal patterns",
}


def _money(v, unit=None):
    if v is None:
        return ""
    if unit and unit != "USD":
        return f"{v:g} {unit}"
    if abs(v) >= 1e6:
        return f"${v / 1e6:,.0f}M"
    return f"{v:g}"


def expected(item):
    """A short reading of the gold result, e.g. 'answer: $16,207M; warnings: period_mismatch'."""
    g = item["gold_result"]
    out = g["outcome"]
    unit = g.get("unit")
    if "val" in g:
        out += ": " + _money(g["val"], unit)
    elif "vals" in g:
        out += ": " + ", ".join(_money(v, unit) for v in g["vals"])
        if "difference" in g:
            out += f" (difference {_money(g['difference'], unit)})"
    elif "absolute_change" in g:
        out += f": change {_money(g['absolute_change'], unit)}"
    if "original_val" in g:
        out += f" (first reported {_money(g['original_val'], unit)})"
    if item.get("required_warnings"):
        out += "; warnings: " + ", ".join(item["required_warnings"])
    return out


def why_wrong(score, gold_outcome, answer=""):
    """A note built from the frozen scorer's fields, for a record it marked wrong."""
    notes = []
    d = score.get("detail") or {}
    if answer.startswith("I could not verify an answer"):
        notes.append("withheld: the draft failed verification")
    if score.get("path") == "not_meaningful" and d.get("percentages"):
        notes.append("gave a percent change on a zero or negative base")
    if score.get("path") == "refusal" and not score.get("appropriate_refusal"):
        if d.get("financial_numbers"):
            notes.append(f"stated a figure; expected {gold_outcome}")
        elif gold_outcome == "answer":
            notes.append("no figure given; an answer was expected")
        else:
            notes.append(f"refusal not recognised as '{gold_outcome}'")
    if score.get("concept") == "incorrect":
        notes.append("wrong XBRL concept")
    if score.get("concept") == "qualified_alternative":
        notes.append("used an alternative concept")
    if score.get("period_ok") is False:
        notes.append("wrong fiscal period")
    if score.get("calculation_ok") is False:
        notes.append("calculation wrong")
    for path in ("canonical", "qualified_alternative", "not_meaningful"):
        c = d.get(path)
        if not isinstance(c, dict):
            continue
        if c.get("missing"):
            notes.append("expected figure not stated: " + ", ".join(_money(v) for v in c["missing"]))
        if c.get("warnings_missing"):
            notes.append("missing warning: " + ", ".join(c["warnings_missing"]))
        if c.get("contradiction"):
            notes.append("states a contradicting figure")
        if c.get("sign_ok") is False:
            notes.append("sign wrong")
        if c.get("fiscal_years_ok") is False:
            notes.append("fiscal year wrong")
        if c.get("eps_label_ok") is False:
            notes.append("EPS basic/diluted label wrong")
    return "; ".join(dict.fromkeys(notes)) or "scored wrong (see score record)"


def build_rows(root):
    root = Path(root)
    items = json.loads((root / QUESTIONS).read_text(encoding="utf-8"))
    v02 = {r["id"]: r for r in json.loads((root / V02_RUN).read_text(encoding="utf-8"))["items"]}
    v01 = {r["id"]: r for r in json.loads((root / V01_RUN).read_text(encoding="utf-8"))["items"]}
    rows = []
    for it in items:
        a, b = v02[it["id"]], v01[it["id"]]
        a_ok, b_ok = bool(a["score"]["final_correct"]), bool(b["score"]["final_correct"])
        rows.append({
            "id": it["id"],
            "layer": it["layer"],
            "question": it["question"],
            "expected": expected(it),
            "v02_answer": (a.get("render") or {}).get("answer", ""),
            "v02_correct": "yes" if a_ok else "no",
            "v02_note": "" if a_ok else V02_NOTES.get(it["id"]) or why_wrong(a["score"], it["gold_outcome"], a["render"]["answer"]),
            "v01_answer": b.get("answer", ""),
            "v01_correct": "yes" if b_ok else "no",
            "v01_note": "" if b_ok else why_wrong(b["score"], it["gold_outcome"], b.get("answer", "")),
        })
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".", help="repository root")
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args(argv)
    rows = build_rows(args.root)
    out = Path(args.root) / args.out
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    n = len(rows)
    print(f"{out}: {n} rows; v0.2 correct {sum(r['v02_correct'] == 'yes' for r in rows)}/{n}, "
          f"v0.1 correct {sum(r['v01_correct'] == 'yes' for r in rows)}/{n}")


if __name__ == "__main__":
    main()
