"""v0.5 company guard (docs/v0.5-company-guard-plan.md) on a small registrant table."""
import pytest

from secqa import edgar, guards
from secqa.engine import company_guard as g

ROWS = {str(i): r for i, r in enumerate([
    {"cik_str": 764478, "ticker": "BBY", "title": "BEST BUY CO INC"},
    {"cik_str": 1512673, "ticker": "XYZ", "title": "Block, Inc."},
    {"cik_str": 40704, "ticker": "GIS", "title": "GENERAL MILLS INC"},
    {"cik_str": 320187, "ticker": "NKE", "title": "NIKE, Inc."},
    {"cik_str": 19617, "ticker": "JPM", "title": "JPMORGAN CHASE & CO"},
    {"cik_str": 4962, "ticker": "AXP", "title": "AMERICAN EXPRESS CO"},
    {"cik_str": 24741, "ticker": "GLW", "title": "CORNING INC /NY"},
    {"cik_str": 27419, "ticker": "TGT", "title": "TARGET CORP"},
    {"cik_str": 1534155, "ticker": "AGMH", "title": "AGM GROUP HOLDINGS, INC."},
    {"cik_str": 1000000, "ticker": "HERE", "title": "Here Group Ltd"},
    {"cik_str": 320193, "ticker": "AAPL", "title": "Apple Inc."},
    {"cik_str": 200406, "ticker": "JNJ", "title": "JOHNSON & JOHNSON"},
    {"cik_str": 2488, "ticker": "AMD", "title": "ADVANCED MICRO DEVICES INC"},
    {"cik_str": 36270, "ticker": "MTB", "title": "M&T BANK CORP"},
    {"cik_str": 1043277, "ticker": "CHRW", "title": "C. H. ROBINSON WORLDWIDE, INC."},
    {"cik_str": 728535, "ticker": "JBHT", "title": "HUNT J B TRANSPORT SERVICES INC"},
    {"cik_str": 1013237, "ticker": "FDS", "title": "FACTSET RESEARCH SYSTEMS INC"},
    {"cik_str": 1489393, "ticker": "LYB", "title": "LyondellBasell Industries N.V."},
    {"cik_str": 5272, "ticker": "AIG", "title": "AMERICAN INTERNATIONAL GROUP, INC."},
    {"cik_str": 1001250, "ticker": "EL", "title": "ESTEE LAUDER COMPANIES INC"},
    {"cik_str": 1065088, "ticker": "EBAY", "title": "EBAY INC"},
    {"cik_str": 726958, "ticker": "CASY", "title": "CASEYS GENERAL STORES INC"},
])}
COVERED = ["AAPL", "JNJ", "AMD", "PFE", "KO", "NVDA", "PEP", "MSFT"]


@pytest.fixture(autouse=True)
def _table(monkeypatch):
    real = edgar._cached
    monkeypatch.setattr(edgar, "_cached", lambda name, url, refresh=False:
                        ROWS if name == "company_tickers.json" else real(name, url, refresh))
    g.index.cache_clear()
    yield
    g.index.cache_clear()


@pytest.mark.parametrize("q, found", [
    ("What is the year end FY2019 total amount of inventories for Best Buy?", "Best Buy Co Inc"),
    ("How much did Block (formerly known as Square) generate in operating cash flow in FY2020?", "Block, Inc."),
    ("What is the FY2020 free cash flow for General Mills?", "General Mills Inc"),
    ("How much total current assets did Nike have at the end of FY2019?", "NIKE, Inc."),
    ("Are JPM's gross margins consistent?", "JPM"),
    ("What was JPMorgan's net income in 2022?", "Jpmorgan Chase & Co"),
    ("What was the largest liability in American Express's balance sheet in 2022?", "American Express Co"),
    ("How much has the effective tax rate of Corning changed?", "Corning Inc /Ny"),
    ("Compare the revenue of Apple and Target in fiscal 2023.", "Target Corp"),
    ("What was C.H. Robinson's net income in 2022?", "C. H. ROBINSON WORLDWIDE, INC."),      # v0.5.1 prefix
    ("What was J.B. Hunt's total revenue in fiscal 2022?", "HUNT J B TRANSPORT SERVICES INC"),  # inverted title
    ("What was FactSet's net income in 2022?", "FACTSET RESEARCH SYSTEMS INC"),            # first word
    ("By how much did LyondellBasell's operating income change?", "LyondellBasell Industries N.V."),
    ("What were American International Group's total assets in FY2020?", "AMERICAN INTERNATIONAL GROUP, INC."),  # v0.5.2
    ("What were Estée Lauder Companies (The)'s total assets in FY2022?", "ESTEE LAUDER COMPANIES INC"),   # accents
    ("What was eBay Inc.'s net income in 2022?", "EBAY INC"),                                           # mixed case
    ("What was Casey's total revenue in fiscal 2021?", "CASEYS GENERAL STORES INC"),                     # no apostrophe
])
def test_uncovered_company_is_refused(q, found):
    r = g.check(q, COVERED)
    assert r["refuse"] == "company_not_covered" and found.lower() in [c.lower() for c in r["companies"]]


@pytest.mark.parametrize("q", [
    "What was Apple's revenue in fiscal 2024?",
    "Compare Nvidia and AMD operating income in FY2024.",
    "What was J&J's R&D in 2022?", "How did JnJ's US sales growth compare in FY2022?",
    "What is Coca Cola's FY2021 COGS % margin?",
    "At the Pepsico AGM held on May 3, 2023, what was the outcome of the vote?",   # AGM: a meeting, not AGMH
    "You are an analyst. Here is the question: what was Pfizer's revenue in 2021?",  # "Here": a word
    "What was Microsoft's EPS and EBITDA in FY2023?",
    "If we exclude the impact of M&A, which segment dragged down Pfizer's growth?",   # M&A, not M&T Bank
])
def test_covered_or_no_company_passes(q):
    assert g.check(q, COVERED) is None


def test_covered_set_is_the_active_universe():
    q = "What was Pfizer's revenue in FY2024?"
    assert g.check(q, ["AAPL"])["companies"] == ["Pfizer"]
    assert g.check(q, ["AAPL", "PFE"]) is None


def test_missing_registrant_table_disables_detection(monkeypatch):
    def missing(name, url, refresh=False):
        raise edgar.NotDownloaded(name)
    monkeypatch.setattr(edgar, "_cached", missing)
    g.index.cache_clear()
    assert g.check("What was Best Buy's revenue in 2023?", COVERED) is None


def test_input_check_rejects_before_any_model_call():
    with pytest.raises(guards.InputError, match="Best Buy"):
        guards.check_input("What was Best Buy's revenue in fiscal 2023?")
