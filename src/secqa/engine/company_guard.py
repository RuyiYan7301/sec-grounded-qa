"""Company guard (v0.5, docs/v0.5-company-guard-plan.md): refuse questions about companies the system does not cover.

Deterministic, before the planner, no model call. The planner's company field is an enum of the covered
tickers and its refusal reasons have none for an uncovered company, so without this check a question about,
say, Best Buy can be answered for BMY.

    check(question) -> None                      the planner runs as before
                     -> {"refuse": "company_not_covered", "companies": [...], "detail": ...}
"""
import functools
import json
import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

from .. import edgar, universe

SUFFIXES = {"inc", "incorporated", "corp", "corporation", "co", "company", "companies", "ltd", "limited", "plc",
            "llc", "lp", "holdings", "holding", "group", "the", "sa", "nv", "ag", "se", "de", "new", "cl", "class",
            "a", "b", "trust", "international", "intl", "enterprises", "technologies", "industries"}
# all-caps tokens that look like tickers but are financial or common abbreviations
ABBREVIATIONS = {"FY", "FYE", "US", "USA", "USD", "EPS", "CEO", "CFO", "COO", "GAAP", "EBIT", "EBITDA", "COGS", "CAGR",
                 "ROE", "ROA", "ROI", "ROIC", "FCF", "PPE", "PPNE", "SGA", "TTM", "YOY", "QOQ", "IPO", "ETF", "AI", "SEC",
                 "OK", "IT", "R", "D", "Q", "NI", "OCF", "CAPEX", "LTM", "MD", "MDA", "ESG", "API", "SAAS", "IRS",
                 "UK", "EU", "AND", "OR", "THE", "OF", "IN", "TO", "ON", "AT", "BY", "AS", "VS", "NA", "ALL", "ANY",
                 "NEW", "NOW", "ONE", "TWO", "ARE", "WAS", "HAS", "FOR", "GDP", "KPI", "MRQ", "PE", "PB", "DTE", "EV",
                 "DPS", "AR", "AP", "NWC", "DSO", "DPO", "DIO", "AGM", "EGM", "CTO", "HR", "PR", "LLC"}
# one-word names that are also common or financial words: never a mention on their own
STOP = {"revenue", "revenues", "income", "net", "gross", "operating", "total", "cash", "debt", "assets", "equity",
        "margin", "sales", "cost", "costs", "profit", "expense", "expenses", "growth", "capital", "free", "fiscal",
        "annual", "quarter", "quarterly", "year", "years", "report", "statement", "balance", "sheet", "flow",
        "flows", "share", "shares", "stock", "dividend", "dividends", "interest", "tax", "taxes", "research",
        "development", "general", "administrative", "inventory", "goodwill", "earnings", "liabilities",
        "american", "united", "national", "first", "global", "best",
        "progressive", "public", "southern", "eastern", "western", "northern", "pacific", "atlantic", "central",
        "energy", "health", "healthcare", "financial", "bank", "realty", "properties", "resources", "systems",
        "data", "digital", "solutions", "services", "partners", "power", "water", "gas", "oil",
        "compare", "between", "change", "changed", "using", "based", "what", "how", "which", "did", "does", "was",
        "were", "is", "the", "in", "of", "and", "for", "from", "to", "at", "its", "their", "q1", "q2", "q3", "q4",
        "january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
        "november", "december", "monday", "friday", "us", "usd", "million", "billion", "percent", "ratio",
        "average", "current", "long", "short", "term", "ended", "ending", "end", "according", "answer", "only",
        "information", "provided", "details", "outlined", "within", "please", "state", "explain", "why"}
UNCOVERED_FORMS = {"jpmorgan": "JPM", "jp morgan": "JPM", "amex": "AXP", "berkshire": "BRK.B", "goldman": "GS",
                   "morgan stanley": "MS", "wells fargo": "WFC", "bank of america": "BAC", "citi": "C"}
COMMON_FORMS = {  # covered companies: frequent forms the SEC titles and the prompt names do not contain
    "JNJ": ["j&j", "jnj", "johnson and johnson"], "PG": ["p&g", "procter and gamble"], "GOOGL": ["google"],
    "META": ["facebook", "meta"], "KO": ["coke", "coca cola"], "XOM": ["exxon", "exxon mobil"],
    "T": ["at&t", "att"], "LLY": ["lilly"], "DIS": ["disney"], "BKNG": ["booking holdings", "priceline"],
    "MDLZ": ["mondelez"], "HD": ["home depot"], "UNH": ["unitedhealth", "united health"],
    "RTX": ["raytheon"], "TMUS": ["t mobile"], "PM": ["philip morris"], "MO": ["altria"],
    "GE": ["general electric"], "GM": ["general motors"], "GD": ["general dynamics"], "UPS": ["united parcel"],
    "NEE": ["nextera"], "SO": ["southern company"], "BMY": ["bristol myers", "bms"], "CVS": ["cvs"],
}


def norm(text):
    t = text.lower().replace("&", " & ").replace("’", "'")
    t = re.sub(r"\s*/[a-z]{2,3}/?(?=\s|$)", " ", t)          # SEC state markers: "CORNING INC /NY", "/DE/"
    t = re.sub(r"'s\b", "", t)
    t = re.sub(r"[^a-z0-9& ]+", " ", t)
    toks = [w for w in t.split() if w]
    while toks and toks[-1] in SUFFIXES:
        toks.pop()
    while toks and toks[0] == "the":
        toks.pop(0)
    return " ".join(toks)


@functools.lru_cache(maxsize=1)
def index():
    """-> (names: {normalized name: (cik, display)}, tickers: {TICKER: cik}, covered: {cik: ticker})."""
    try:                                                  # read the cache only; `secqa setup` downloads it
        rows = list(edgar._cached("company_tickers.json", "https://www.sec.gov/files/company_tickers.json").values())
    except edgar.NotDownloaded:
        rows = []                                         # no registrant index: uncovered names are not detected
    filers = json.loads(universe.MANIFEST.read_text(encoding="utf-8"))["filers"]   # {ticker: {cik, name, ...}}
    covered = {int(f["cik"]): t for t, f in filers.items()}
    names, tickers, titles = {}, {}, {}
    for r in rows:
        cik, n = int(r["cik_str"]), norm(r["title"])
        titles.setdefault(cik, r["title"])
        tickers.setdefault(r["ticker"].upper().replace("-", "."), cik)
        if n:
            names.setdefault(n, (cik, r["title"]))
    for n, tk in UNCOVERED_FORMS.items():                 # frequent short forms of uncovered companies
        if tk in tickers:
            names.setdefault(norm(n), (tickers[tk], titles.get(tickers[tk], tk)))
    for t, f in filers.items():                           # covered names win
        cik = int(f["cik"])
        for n in [f["name"], t] + COMMON_FORMS.get(t, []):
            names[norm(n)] = (cik, f["name"])
        tickers[t] = cik
    return names, tickers, covered


def mentions(question):
    """[(start, end, cik, display, kind)] non-overlapping, longest first, covered preferred on equal spans."""
    names, tickers, covered = index()
    toks = [(m.start(), m.end(), m.group()) for m in re.finditer(r"[A-Za-z0-9&][A-Za-z0-9&.'’\-]*", question)]
    cands = []
    for i in range(len(toks)):
        for j in range(i, min(i + 6, len(toks))):
            span = question[toks[i][0]:toks[j][1]]
            n = norm(span)
            if not n or n not in names:
                continue
            words = n.split()
            if len(words) == 1:
                raw = toks[i][2]
                if (i == 0 or not raw[:1].isupper() or words[0] in STOP or words[0] in ENGLISH_STOP_WORDS
                        or len(words[0]) < 3 or re.sub(r"(['’]S)?\.?$", "", raw.upper()) in ABBREVIATIONS):
                    if not (words[0] in {norm(x) for xs in COMMON_FORMS.values() for x in xs}
                            and names[n][0] in covered):
                        continue
            cik, disp = names[n]
            cands.append((toks[i][0], toks[j][1], cik, disp, "name"))
    for s, e, raw in toks:
        tk = re.sub(r"(['’]s)$", "", raw).rstrip(".").upper()
        if raw.rstrip(".").replace("'s", "").replace("’s", "").isupper() and len(tk) >= 2 \
                and tk not in ABBREVIATIONS and tk in tickers:
            cands.append((s, e, tickers[tk], tk, "ticker"))
    cands.sort(key=lambda c: (-(c[1] - c[0]), c[2] not in covered, c[0]))
    taken, out = [], []
    for c in cands:
        if any(c[0] < b and a < c[1] for a, b in taken):
            continue
        taken.append((c[0], c[1]))
        out.append(c)
    return sorted(out)


def check(question, covered_tickers=None):
    """covered_tickers: the active universe (default: edgar.FILERS, 8 filers in the app, 85 after activate())."""
    _, tickers, _ = index()
    cov = {tickers[t] for t in (covered_tickers if covered_tickers is not None else edgar.FILERS) if t in tickers}
    uncovered = [m for m in mentions(question) if m[2] not in cov]
    if not uncovered:
        return None
    found = sorted({m[3].title() if m[3].isupper() and m[4] == "name" else m[3] for m in uncovered})
    return {"refuse": "company_not_covered", "companies": found,
            "detail": f"{', '.join(found)} {'is' if len(found) == 1 else 'are'} not covered by this system "
                      f"(it answers for {len(cov)} large US companies)"}
