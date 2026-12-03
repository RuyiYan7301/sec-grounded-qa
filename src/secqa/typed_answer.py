"""Answer a question with the v0.2 typed engine and return the same structured Answer the CLI and web demo show.

planner (typed plan, schema-validated, one repair) -> deterministic execution -> renderer (one call). Facts,
warnings and the step trace come from the engine's structured output, never from the rendered wording.

Safety net (product only, added after peer-test rehearsal; the frozen benchmark scores the renderer's raw text):
if the rendered answer states a number that matches no evidence value or computed result, that text is not
shown. The answer is written from the computed result by code instead, the model's text is kept as the
draft, and the failed check is listed, so a wrong figure never reaches the reader.
"""
import json
import re
import time
from functools import lru_cache

import yaml

from . import config, edgar, guards, response, tracing
from .engine import execute, llm, plan, render, resolve
from .facts import Store

REFUSALS = {"out_of_ontology", "not_reported", "unsupported", "out_of_range", "unsupported_operation",
            "not_meaningful", "invalid_plan", "ambiguous_concept"}


@lru_cache(maxsize=1)
def _engine():
    o = yaml.safe_load((config.REPO_ROOT / "data" / "metric_ontology.yaml").read_text(encoding="utf-8"))
    return o, resolve.SnapshotSource(Store())


def _result_numbers(result):
    out = []

    def walk(x):
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            out.append(float(x))
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(result)
    return out


def untraced_numbers(answer, ex):
    """Numbers in the rendered answer that match no evidence value and no computed result (magnitudes; values
    may be written in millions or billions; percentages may be a result or a ratio of two evidence values)."""
    from .agent import numbers_in
    answer = _plain(answer)
    vals = [abs(e["value"]) for e in ex.get("evidence", []) if isinstance(e.get("value"), (int, float))]
    vals += [abs(v) for v in _result_numbers(ex.get("result"))]
    res = ex.get("result") or {}
    if isinstance(res.get("current"), (int, float)) and isinstance(res.get("original"), (int, float)):
        vals.append(abs(res["current"] - res["original"]))                     # size of a restatement
    context = [abs(v) for v in _result_numbers(ex.get("alignment"))]          # e.g. days between period ends
    context += [abs(v) for w in ex.get("warnings", []) for v in _result_numbers({k: x for k, x in w.items() if k != "code"})]
    cands = vals + [v / 1e6 for v in vals] + [v / 1e9 for v in vals]
    bad = []
    for v, raw, pct in numbers_in(answer):
        if pct:
            ok = any(abs(v - c) <= 0.15 for c in vals) or any(
                b and abs(abs(100 * (a - b) / b) - v) <= 0.15 or b and abs(100 * a / b - v) <= 0.15
                for a in vals for b in vals)
        else:   # exact to the precision written: "$3.07 billion" may round 3,074 million, "$18,350 million" may not
            ok = any(abs(v - c) <= _half_unit(raw, v) + 1e-9 * max(c, 1) for c in cands) or any(abs(v - c) < 0.5 for c in context)
        if not ok:
            bad.append(raw)
    return bad + misplaced_numbers(answer, ex)


def _plain(text):
    """Drop thousands separators so "14,948.5 million" parses as one number (the shared parser splits it)."""
    return re.sub(r"(?<=\d),(?=\d{3}(?:\D|$))", "", text)


def _half_unit(raw, value):
    """Half of the last written digit, in the units of `value` (numbers_in has applied any scale word)."""
    m = re.search(r"(\d[\d,]*)(?:\.(\d+))?", raw)
    if not m:
        return 0.0
    shown = float(m.group(1).replace(",", "") + ("." + m.group(2) if m.group(2) else ""))
    scale = value / shown if shown else 1.0
    return 0.5 * 10 ** -(len(m.group(2) or "")) * scale


YEAR = re.compile(r"\b(?:FY\s?|fiscal\s+(?:year\s+)?)?(20[0-3]\d)\b", re.I)
CHANGE_WORDS = re.compile(r"\b(chang|increas|decreas|ris|rose|fell|fall|grew|grow|declin|drop|up|down|differen|gap|"
                          r"higher|lower|more|less|exceed|growth|reduc|larger|smaller|greater|bigger|than|by\s+\$)", re.I)


def misplaced_numbers(answer, ex):
    """A computed number written next to the wrong quantity: a fiscal year's value in a clause that names only
    other years, or a change written as if it were one year's value (a clause naming exactly one year and no
    word of change). Checked clause by clause; numbers match to 0.05% (scaled to millions or billions)."""
    from .agent import numbers_in
    roles = []
    for e in ex.get("evidence", []):
        if isinstance(e.get("value"), (int, float)) and e.get("fy"):
            roles.append((abs(e["value"]), ("year", int(e["fy"][2:]))))
    res = ex.get("result") or {}
    for k in ("absolute_change", "difference", "pp_change"):
        if isinstance(res.get(k), (int, float)) and not isinstance(res.get(k), bool):
            roles.append((abs(res[k]), ("change", None)))
    bad = []
    # split sentences, and before "and in / for / at ..." clauses, but not inside "2023, 2024, and 2025" lists
    for clause in re.split(r"(?<=[.;])\s+|,\s+(?:and\s+(?=(?:in|for|at|by|during)\b)|while\b|whereas\b|compared\b)",
                           _plain(answer)):
        years = {int(y) for y in YEAR.findall(clause)}
        if not years:
            continue
        for v, raw, pct in numbers_in(clause):
            if pct:
                continue
            hit = [role for val, role in roles if abs(v - val) <= 0.0005 * max(val, 1)]
            if not hit:
                continue
            if all(r[0] == "year" and r[1] not in years for r in hit):
                bad.append(f"{raw} (a value of FY{'/'.join(str(r[1]) for r in hit)} written next to {sorted(years)})")
            elif all(r[0] == "change" for r in hit) and len(years) == 1 and not CHANGE_WORDS.search(clause):
                bad.append(f"{raw} (the change written as one year's value)")
    return bad


LABELS = {"value": "value", "values": "values", "absolute_change": "change", "percent_change": "percent change",
          "pp_change": "change in percentage points", "difference": "difference", "current": "as presented now",
          "original": "as first reported", "magnitude_change_pct": "change in magnitude"}


def from_result(p, ex):
    """A plain answer written by code from the computed result and its display strings."""
    names = ", ".join(guards.NAMES.get(t, t) for t in p.get("companies", []))
    metric = p.get("metric", "").replace("_", " ")
    shown = render.display(ex) or {}
    parts = []
    for k, v in shown.items():
        if isinstance(v, dict):
            parts.append("; ".join(f"{per}: {s}" for per, s in v.items()))
        else:
            parts.append(f"{LABELS.get(k, k.replace('_', ' '))}: {v}")
    text = f"{names} {metric}, {' to '.join(p.get('periods', []))}: " + "; ".join(parts) + "."
    if ex.get("warnings"):
        text += " Note: " + " ".join(w.get("detail", "").rstrip(".") + "." for w in ex["warnings"])
    return text + " (Written from the computed result; the figures and their filings are listed below.)"


def _fact(e):
    fy, first_fy = response._filing_fy(e["ticker"], e["accession"]), response._filing_fy(e["ticker"], e.get("first_accession") or e["accession"])
    same = (e.get("first_accession") or e["accession"]) == e["accession"]
    prov = (f"Reported in the {response._name(e.get('form', '10-K'), fy, e.get('filed', ''))}." if same else
            f"{e['fy']} value as shown in the {response._name(e.get('form', '10-K'), fy, e.get('filed', ''))}, the latest "
            f"annual report that includes it. First reported in the "
            f"{response._name('10-K', first_fy, e.get('first_filed', ''))}"
            + ("; revised since (see warnings)." if e.get("other_values") else "; unchanged since."))
    from .tools import display
    return response.Fact(
        ticker=e["ticker"], concept=e["concept"], label=e.get("metric") or e["concept"], period=e["fy"],
        value=e["value"], unit=e["unit"], display=display(e["value"], e["unit"]), period_end=e["period_end"],
        accession=e["accession"], form=e.get("form", "10-K"), filed=e.get("filed", ""), filing_fiscal_year=fy,
        url=edgar.filing_url(e["ticker"], e["accession"]), first_accession=e.get("first_accession") or e["accession"],
        first_form="10-K", first_filed=e.get("first_filed") or e.get("filed", ""), first_filing_fiscal_year=first_fy,
        provenance=prov, restated=False)


def ask(question, model=None, post=None, route_why=None, route_calls=()):
    """question already validated and composed by response.ask."""
    o, src = _engine()
    log = llm.CallLog()
    t0 = time.perf_counter()
    kw = {"post": post} if post else {}
    p = plan.make_plan(question, log, model=model, **kw)
    steps = [response.ToolCall(tool="plan", args={"question": question}, ok=p["status"] == "valid",
                               summary=json.dumps(p["plan"]) if p["plan"] else "invalid plan after one repair")]
    if p["status"] != "valid":
        ex = {"outcome": "invalid_plan", "reason": "the question could not be turned into a valid plan",
              "evidence": [], "warnings": []}
        answer = ("I could not turn this question into a plan I can execute, so I am not giving an answer. "
                  "Try naming the company, the figure and the fiscal year.")
    else:
        with tracing.span("secqa.execute", **{"secqa.plan": p["plan"]}) as sp:
            ex = execute.execute(p["plan"], question, src, o)
            sp.set("secqa.outcome", ex["outcome"])
            sp.set("secqa.evidence", len(ex.get("evidence", [])))
            sp.set("secqa.warnings", ",".join(w["code"] for w in ex.get("warnings", [])))
        steps.append(response.ToolCall(tool="execute", args={}, ok=ex["outcome"] == "answer",
                                       summary=f"outcome {ex['outcome']}; {len(ex.get('evidence', []))} evidence items; "
                                               f"warnings: {', '.join(w['code'] for w in ex.get('warnings', [])) or 'none'}"))
        answer = render.render(question, p["plan"], ex, log, model=model, **kw)["answer"]
        steps.append(response.ToolCall(tool="render", args={}, ok=True, summary=f"{len(answer)} characters"))
    warns = [guards.warning(w["code"], w.get("detail", "")) for w in ex.get("warnings", [])]
    for w in warns:
        pat = response.MENTIONED.get(w["code"])
        w["mentioned_in_answer"] = None if pat is None else bool(pat.search(answer))
    bad = untraced_numbers(answer, ex) if ex["outcome"] == "answer" else []
    checks = [f"number not traced to evidence or result: {b}" for b in bad]
    draft = None
    if bad:                            # never show a figure the engine did not compute
        draft, answer = answer, from_result(p["plan"], ex)
        for w in warns:
            w["mentioned_in_answer"] = True
        checks.append("the model's wording was replaced by an answer written from the computed result")
    if ex["outcome"] != "answer":
        status = "declined"            # no figure is given; the answer states why
    elif bad:
        status = "traceable"           # figures now come from code, but a check failed
    elif any(w["mentioned_in_answer"] is False for w in warns):
        status = "traceable"
    else:
        status = "verified_with_warnings" if warns else "verified"
    calls = list(route_calls) + log.calls
    if route_why:
        steps.insert(0, response.ToolCall(tool="route", args={}, ok=True, summary=route_why))
    return response.Answer(
        question=question, answer=answer, status=status, model=model or config.DEFAULT_MODEL, mode="typed",
        facts=[_fact(e) for e in ex.get("evidence", [])], sources=[], tool_calls=steps,
        checks=checks, warnings=warns, grounded=True, ungrounded_numbers=bad, draft=draft,
        latency_s=round(time.perf_counter() - t0, 1), llm_calls=len(calls),
        tokens=sum((c["prompt_tokens"] or 0) + (c["output_tokens"] or 0) for c in calls))
