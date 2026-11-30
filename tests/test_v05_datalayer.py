"""v0.5 data-layer fixes 6-9 (docs/v0.5-datalayer-plan.md), on small synthetic sources."""
from secqa import ontology
from secqa.engine import execute, scope_checks


class _Src:
    policy = "latest_in_snapshot"

    def __init__(self, vals, other=None, store=None):
        self.vals, self.other = vals, other or {}
        if store is not None:
            self.store = store

    def cell(self, ticker, mid, metric, fy, tag):
        if tag not in self.vals:
            return None
        return {"ticker": ticker, "metric": mid, "fy": f"FY{fy}", "concept": tag, "value": self.vals[tag],
                "unit": "shares" if "Shares" in tag else "USD", "period_start": None, "period_end": "2024-12-31",
                "accession": "a2", "form": "10-K", "filed": "2025-02-01", "other_values": self.other.get(tag, [])}


def _run(src, mid):
    v = execute.resolve_value(src, ontology.load(), "X", mid, 2024)
    return v, [w["code"] for w in v["warnings"]]


def test_rd_total_below_its_part_uses_the_part():               # JNJ: acquired IPR&D tagged as R&D
    v, codes = _run(_Src({"ResearchAndDevelopmentExpense": 483,
                          "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost": 15_085}), "research_and_development")
    assert v["value"] == 15_085 and v["status"] == "fallback_with_warning" and codes == ["total_below_part"]
    v, codes = _run(_Src({"ResearchAndDevelopmentExpense": 15_568,
                          "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost": 15_085}), "research_and_development")
    assert v["value"] == 15_568 and codes == []                  # a total above its part is kept


def test_debt_total_below_noncurrent_part_uses_the_parts():     # PFE FY2020
    v, codes = _run(_Src({"LongTermDebt": 4_000, "LongTermDebtNoncurrent": 37_133, "LongTermDebtCurrent": 2_002}),
                    "long_term_debt")
    assert v["status"] == "derived_sum" and v["value"] == 39_135 and codes == ["total_below_part", "derived_sum"]
    v, codes = _run(_Src({"LongTermDebt": 4_000, "LongTermDebtNoncurrent": 37_133}), "long_term_debt")
    assert v["value"] == 37_133 and codes == ["total_below_part"]


def test_share_count_scale():
    later = {"WeightedAverageNumberOfSharesOutstandingBasic": 746.3}
    other = {"WeightedAverageNumberOfSharesOutstandingBasic": [{"val": 746_300_000, "accn": "a1"}]}
    v, codes = _run(_Src(later, other), "weighted_shares_basic")                 # MCD FY2021
    assert v["value"] == 746_300_000 and codes == ["scale_corrected"]
    v, codes = _run(_Src({"WeightedAverageNumberOfSharesOutstandingBasic": 1_117_260}), "weighted_shares_basic")
    assert v["value"] == 1_117_260 and codes == ["scale_suspect"]                 # COP FY2019
    v, codes = _run(_Src({"WeightedAverageNumberOfSharesOutstandingBasic": 1_078_030_000}), "weighted_shares_basic")
    assert codes == []


class _Store:
    def __init__(self, recs):
        self.facts = {"X": {"ResearchAndDevelopmentExpense": recs}}


def test_basis_change_in_the_same_filing_is_flagged():         # MMM
    recs = [{"accn": "a2", "end": "2022-12-31", "val": 800, "other_values": [{"val": 1_100}]}]
    src = _Src({"ResearchAndDevelopmentExpense": 700}, store=_Store(recs))
    assert _run(src, "research_and_development")[1] == ["concept_basis_changed"]
    units = [{"accn": "a2", "end": "2022-12-31", "val": 800_000, "other_values": [{"val": 800}]}]
    assert _run(_Src({"ResearchAndDevelopmentExpense": 700}, store=_Store(units)), "research_and_development")[1] == []
    other_filing = [{"accn": "a1", "end": "2022-12-31", "val": 800, "other_values": [{"val": 1_100}]}]
    assert _run(_Src({"ResearchAndDevelopmentExpense": 700}, store=_Store(other_filing)), "research_and_development")[1] == []


def test_extra_fallbacks_only_after_not_reported():
    v, codes = _run(_Src({"RegulatedAndUnregulatedOperatingRevenue": 20_956}), "revenue")      # NEE
    assert v["status"] == "fallback_with_warning" and v["value"] == 20_956 and codes == ["scope"]
    v, _ = _run(_Src({"Revenues": 21_000, "RegulatedAndUnregulatedOperatingRevenue": 20_956}), "revenue")
    assert v["value"] == 21_000                                                                # ontology first
    two = {"RegulatedAndUnregulatedOperatingRevenue": [{"val": 7_351, "accn": "a2"}]}
    v, _ = _run(_Src({"RegulatedAndUnregulatedOperatingRevenue": 28_768}, two), "revenue")    # co-registrant rows
    assert v["status"] == "ambiguous_concept" and v["value"] is None
    assert set(scope_checks.EXTRA_FALLBACKS) == {"revenue", "net_income", "cost_of_revenue"}
