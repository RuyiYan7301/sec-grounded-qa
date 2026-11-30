"""Human verification of a test set's gold answers against the 10-K itself.

    python -m secqa.evaluation.human_verify build data/eval/v0.2/qa_test.json results/human_verify/t1
    python -m secqa.evaluation.human_verify tally results/human_verify/t1

`build` writes, for a person (not a model) to work through:
  worksheet.md   one section per item: the question, the expected outcome and value, and for every gold fact
                 the metric's definition, the filing (with its EDGAR link) and the 10-K lines where the value
                 is printed;
  verdicts.csv   one row per item to fill in: verdict = agree | disagree | unsure, the value as printed in the
                 filing when it disagrees, and a short note.
`tally` counts the verdicts and lists every disagreement; corrected gold is not written automatically.

The gold was built by this system's own engine and reviewed by models; this is the independent check.
"""
import csv
import json
import sys
from pathlib import Path

from .. import edgar, ontology, universe
from .v2.verify_gold_text import find, forms
from .v4 import sample_cells as sc

VERDICTS = ("agree", "disagree", "unsure")


def _money(v, unit):
    if v is None:
        return "-"
    if unit == "USD" and abs(v) >= 1e6:
        return f"${v / 1e6:,.1f} million ({v:,})"
    return f"{v:,} {unit or ''}".strip()


def _edgar_link(ticker, accn):
    return f"https://www.sec.gov/Archives/edgar/data/{edgar.FILERS[ticker]}/{accn.replace('-', '')}/"


def _cell_block(onto, cell, docs_cache):
    t, accn = cell["ticker"], cell["accession"]
    docs = docs_cache.setdefault(t, sc._docs(t))
    doc, report_date, form = docs.get(accn, (None, None, None))
    lines = [f"- **{t} {cell['metric']} {cell['period']}** (period ending {cell['period_end']}): "
             f"{_money(cell['value'], cell['unit'])}",
             f"  - filing: {form or '10-K'} {accn} -> {_edgar_link(t, accn)}",
             "  - " + sc._definition(onto, cell["metric"]).replace("\n", "\n  - ")]
    if doc:
        text = sc._text(t, accn, doc)
        rows = text.split("\n")
        hits = sorted({text.count("\n", 0, p) for s in forms(cell["value"], cell["unit"]) for p in find(text, s)})[:3]
        if hits:
            lines.append("  - where the value is printed:\n```\n" + "\n\n".join(sc._context(rows, i) for i in hits) + "\n```")
        else:
            lines.append("  - value not found printed in the filing text (a sum, a table split by the conversion, or "
                         "a wrong value): check the statement in the filing")
    return "\n".join(lines)


def build(set_path, out_dir):
    onto = ontology.load()
    edgar.FILERS.update({t: c for t, c in universe.filers().items() if t not in edgar.FILERS})
    edgar.ALLOW_FETCH = True
    doc = json.loads(Path(set_path).read_text(encoding="utf-8"))
    items = doc["items"] if isinstance(doc, dict) else doc
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    docs_cache, parts = {}, [
        f"# Human verification worksheet: {set_path}\n",
        "For each item, open the filing link, find the statement line, and record in verdicts.csv whether the "
        "expected answer is right. For refusals (not_reported, out_of_range, ...), check that the refusal is the "
        "right response. Judge from the filing, not from this worksheet's excerpts alone.\n"]
    for it in items:
        res = it.get("gold_result") or {}
        head = [f"## {it['id']}  ({it.get('layer', '')})", f"**Q:** {it['question']}",
                f"**Expected outcome:** {it['gold_outcome']}"]
        if res.get("val") is not None:
            unit = res.get("unit") or (it.get("gold_cells") or [{}])[0].get("unit")
            head.append(f"**Expected value:** {_money(res['val'], unit)}  (tolerance {json.dumps(it.get('tolerance'))})")
        if it.get("required_warnings"):
            head.append(f"**Required warnings:** {', '.join(map(str, it['required_warnings']))}")
        cells = [_cell_block(onto, c, docs_cache) for c in it.get("gold_cells") or []]
        parts.append("\n\n".join(head) + ("\n\n" + "\n".join(cells) if cells else "") + "\n")
        print(it["id"], flush=True)
    (out / "worksheet.md").write_text("\n".join(parts), encoding="utf-8")
    vpath = out / "verdicts.csv"
    if not vpath.exists():                       # never overwrite verdicts already entered
        with open(vpath, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "verdict", "filing_value", "note"])
            for it in items:
                w.writerow([it["id"], "", "", ""])
    print(f"{len(items)} items -> {out}")


def tally(out_dir):
    with open(Path(out_dir) / "verdicts.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    done = [r for r in rows if r["verdict"].strip()]
    bad = [r for r in done if r["verdict"].strip() not in VERDICTS]
    counts = {v: sum(r["verdict"].strip() == v for r in done) for v in VERDICTS}
    summary = {"items": len(rows), "verified": len(done), "counts": counts,
               "invalid_verdicts": [r["id"] for r in bad],
               "disagreements": [r for r in done if r["verdict"].strip() == "disagree"]}
    (Path(out_dir) / "tally.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "disagreements"}, indent=1))
    for r in summary["disagreements"]:
        print("DISAGREE", r["id"], r["filing_value"], "|", r["note"])


if __name__ == "__main__":
    {"build": lambda: build(sys.argv[2], sys.argv[3]), "tally": lambda: tally(sys.argv[2])}[sys.argv[1]]()
