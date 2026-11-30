"""v0.4 2c fixes 3-5 (docs/v0.4-2c-plan.md): scope warnings and one derived value, outside the frozen ontology.

3. opex_is_total_costs: a resolved operating_expenses value within 0.5% of revenue minus operating income is
   the filer's total operating costs (cost of sales included when the filer has any: GM, CAT), so it is not
   comparable with filers whose operating expenses exclude cost of sales. Amended from the plan's
   `opex_includes_cost_of_sales` (which also required a tagged cost-of-revenue concept) after a sweep of all
   85 filers, before any fresh sample: GM tags no us-gaap cost line, so the plan's rule missed it, and UNP and
   BKNG have no cost of sales, so that wording would be wrong for them.
4. cost_of_revenue_partial: a cost_of_revenue resolved through CostOfGoodsAndServicesSold that is below 50% of
   revenue minus operating income, for a filer that tags a larger benefit or service cost line (UNH: products
   only, medical costs are separate).
5. derived_sum: long_term_debt with no total concept but both LongTermDebtNoncurrent and LongTermDebtCurrent at
   the same balance date is reported as their sum, with a note naming both facts.

Values are never changed by 3 and 4: the tag is the filer's own; the answer carries the warning.
"""
from . import resolve

OPEX_TOL = 0.005
PARTIAL_COST = 0.5
LARGER_COST_TAGS = ("PolicyholderBenefitsAndClaimsIncurredNet", "PolicyholderBenefitsAndClaimsIncurredHealthCare",
                    "BenefitsLossesAndExpenses", "CostOfServices")
DEBT_PARTS = ("LongTermDebtNoncurrent", "LongTermDebtCurrent")


def _base(source, ontology, ticker, mid, fy):
    """Every reported candidate value of a base metric (ambiguous candidates included)."""
    m = ontology["metrics"][mid]
    return [x["value"] for c in resolve.candidates(m)
            if (x := source.cell(ticker, mid, m, fy, c["tag"])) is not None]


def _total_costs(source, ontology, ticker, fy):
    """Revenue minus operating income, for each reported revenue candidate; [] when either is missing."""
    oi = _base(source, ontology, ticker, "operating_income", fy)
    return [rev - oi[0] for rev in _base(source, ontology, ticker, "revenue", fy)] if oi else []


def warnings(source, ontology, ticker, mid, fy, cell):
    if mid == "operating_expenses":
        if any(t > 0 and abs(cell["value"] - t) <= OPEX_TOL * t
               for t in _total_costs(source, ontology, ticker, fy)):
            return [{"code": "opex_is_total_costs",
                     "detail": "this operating expenses line equals revenue minus operating income: it is the filer's "
                               "total operating costs, including cost of sales if the filer has any, and is not "
                               "comparable with operating expenses that exclude cost of sales"}]
    if mid == "cost_of_revenue" and cell["concept"] == "CostOfGoodsAndServicesSold":
        m = ontology["metrics"][mid]
        larger = [t for t in LARGER_COST_TAGS
                  if (x := source.cell(ticker, mid, m, fy, t)) is not None and x["value"] > cell["value"]]
        if larger and any(t > 0 and cell["value"] < PARTIAL_COST * t for t in _total_costs(source, ontology, ticker, fy)):
            return [{"code": "cost_of_revenue_partial",
                     "detail": f"{cell['concept']} covers part of the filer's costs; {larger[0]} is tagged separately "
                               "and is larger", "concept": larger[0]}]
    return []


def derived_debt(source, ontology, ticker, fy):
    """long_term_debt from its two parts, or None."""
    m = ontology["metrics"]["long_term_debt"]
    parts = [source.cell(ticker, "long_term_debt", m, fy, t) for t in DEBT_PARTS]
    if any(p is None for p in parts) or len({(p["period_end"], p["unit"]) for p in parts}) > 1:
        return None
    cells = [{**p, "use": "derived_part", "component_of": "long_term_debt"} for p in parts]
    return {"status": "derived_sum", "value": sum(p["value"] for p in parts), "cells": cells,
            "warnings": [{"code": "derived_sum", "detail": f"no total long-term debt is tagged; reported as "
                          f"{DEBT_PARTS[0]} + {DEBT_PARTS[1]} at {parts[0]['period_end']}",
                          "concepts": list(DEBT_PARTS)}]}


# ---------------------------------------------------------------- v0.5 data-layer fixes 6-9 (docs/v0.5-datalayer-plan.md)

PARTS_OF_TOTAL = {   # metric -> (total concept, part concept): the total can never be below the part
    "research_and_development": ("ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"),
    "long_term_debt": ("LongTermDebt", "LongTermDebtNoncurrent"),
}
SHARE_METRICS = ("weighted_shares_basic", "weighted_shares_diluted")
MIN_SHARES = 10_000_000   # no filer in the universe has fewer than 100 million
BASIS_CHANGE = 0.2
EXTRA_FALLBACKS = {   # used only when the ontology's own candidates give not_reported
    "revenue": ("RegulatedAndUnregulatedOperatingRevenue", "total operating revenues of a regulated utility"),
    "net_income": ("NetIncomeLossAvailableToCommonStockholdersBasic",
                   "net income available to common stockholders (after preferred dividends, if any)"),
    "cost_of_revenue": ("CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization",
                        "cost of sales excluding depreciation and amortization"),
}


def total_below_part(source, ontology, ticker, mid, fy, cell):
    """Fix 6: the resolved total is smaller than its own part -> the part-based value, or None."""
    if mid not in PARTS_OF_TOTAL or cell["concept"] != PARTS_OF_TOTAL[mid][0]:
        return None
    m = ontology["metrics"][mid]
    part = source.cell(ticker, mid, m, fy, PARTS_OF_TOTAL[mid][1])
    if part is None or part["unit"] != cell["unit"] or not part["value"] > cell["value"]:
        return None
    w = {"code": "total_below_part",
         "detail": f"{cell['concept']} ({cell['value']:,}) is below its own part {part['concept']} "
                   f"({part['value']:,}), so it is not the total; the part-based value is reported",
         "concepts": [cell["concept"], part["concept"]]}
    if mid == "long_term_debt":
        d = derived_debt(source, ontology, ticker, fy)
        if d:
            return {**d, "warnings": [w] + d["warnings"]}
    return {"status": "fallback_with_warning", "value": part["value"], "cells": [{**part, "use": "fallback_with_warning"}],
            "warnings": [w]}


def _earlier_values(cell):
    return [o["val"] for o in cell.get("other_values") or []]


def scale(mid, cell):
    """Fix 7: a share count below 10 million -> an earlier-filed value 1,000x or 1,000,000x larger, else a warning."""
    if mid not in SHARE_METRICS or not cell["value"] or abs(cell["value"]) >= MIN_SHARES:
        return cell, []
    for v in _earlier_values(cell):
        for k in (1_000, 1_000_000):
            if abs(v - cell["value"] * k) <= 0.001 * abs(v):
                return ({**cell, "value": v, "scale_corrected_from": cell["value"]},
                        [{"code": "scale_corrected", "detail": f"the latest filing reports {cell['value']:,}; an "
                          f"earlier filing reports the same fact as {v:,}, which is used"}])
    return cell, [{"code": "scale_suspect", "detail": f"{cell['value']:,} shares is implausibly small for this "
                   "filer; it is probably reported in thousands or millions"}]


def _scale_pair(a, b):
    """True when a and b differ by a factor of 1,000 or 1,000,000 (a units correction, not a change of scope)."""
    lo, hi = sorted((abs(a), abs(b)))
    return lo > 0 and any(abs(hi - lo * k) <= 0.001 * hi for k in (1_000, 1_000_000))


def basis_changed(source, ticker, cell):
    """Fix 8: the filing this value comes from re-reported this or an earlier period of the same tag by > 20%."""
    store = getattr(source, "store", None)
    if store is None:
        return []
    for r in store.facts.get(ticker, {}).get(cell["concept"], []):
        if r["accn"] != cell["accession"] or r["end"] > cell["period_end"]:
            continue
        for o in r.get("other_values") or []:
            if r["val"] and abs(o["val"] - r["val"]) > BASIS_CHANGE * abs(r["val"]) and not _scale_pair(o["val"], r["val"]):
                return [{"code": "concept_basis_changed",
                         "detail": f"the filing this value comes from re-reported {cell['concept']} for the period "
                                   f"ending {r['end']} as {r['val']:,} (earlier {o['val']:,}); the tag may cover a "
                                   "different scope from that filing on", "concept": cell["concept"]}]
    return []


def extra_fallback(source, ontology, ticker, mid, fy):
    """Fix 9: a concept the ontology lacks, only after not_reported; ambiguous if the filing has two values."""
    if mid not in EXTRA_FALLBACKS:
        return None
    tag, what = EXTRA_FALLBACKS[mid]
    x = source.cell(ticker, mid, ontology["metrics"][mid], fy, tag)
    if x is None:
        return None
    if any(o["accn"] == x["accession"] and o["val"] != x["value"] for o in x.get("other_values") or []):
        return {"status": "ambiguous_concept", "value": None, "cells": [], "warnings": []}
    return {"status": "fallback_with_warning", "value": x["value"], "cells": [{**x, "use": "fallback_with_warning"}],
            "warnings": [{"code": "scope", "detail": f"{mid} resolved through {tag}: {what}", "concept": tag}]}
