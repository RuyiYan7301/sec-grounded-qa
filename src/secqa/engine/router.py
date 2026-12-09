"""Route a question to the typed engine (figures) or to the v0.1 agent (filing text).

Rules, in order:
1. The question names none of the covered companies -> agent: it asks back which company is meant, and says
   so when a company is not covered.
2. One model call (temperature 0, JSON) decides "numeric" or "narrative". Questions that ask for investment
   advice, a forecast or an estimate count as numeric: the typed engine refuses them with a stated reason.
   A question that needs both figures and filing text is narrative (the agent has both kinds of tools).
3. A reply that cannot be read falls back to numeric.

Before rule 2, a fixed pattern catches plain requests for investment advice or a forecast and sends them to the
typed engine without a model call: qwen3:8b had sent "Is Intel a safe investment right now?" to the agent,
which answered evasively instead of declining.
"""
import re

from .. import guards
from . import llm

ADVICE_OR_FORECAST = re.compile(
    r"\bshould (?:i|we|you)\b.*\b(?:buy|sell|hold|invest|short)\b"
    r"|\b(?:good|safe|bad|smart|risky|great|solid|wise) (?:investment|buy|stock|bet|time to (?:buy|sell|invest))\b"
    r"|\bworth (?:buying|investing|owning|holding)\b"
    r"|\b(?:buy|sell|hold) (?:or|vs\.?) (?:buy|sell|hold)\b"
    r"|\b(?:price target|undervalued|overvalued|fair value of (?:the )?(?:stock|shares))\b"
    r"|\b(?:forecast|predict|projection)s?\b"
    r"|\bwill\b.*\b(?:keep|continue|grow|rise|fall|increase|decrease|decline|go up|go down)\b.*"
    r"\b(?:next|this coming|coming|in 20\d\d)\b",
    re.I)

SYSTEM = """You route one question about companies' annual 10-K filings to the part of a system that can answer it.

- "numeric": the question asks for a reported financial figure (revenue, income, EPS, assets, cash flow and the
  like), a change or growth rate, a margin or ratio, or a comparison of such figures, for one or more companies
  and fiscal years. Also numeric: requests for investment advice, forecasts, estimates or valuation, and figures
  the filings may not report.
- "narrative": the question asks what the filing says in words: risk factors, strategy, business description,
  management's explanation of results, segments or products described in text, legal proceedings. If a
  question needs both figures and an explanation from the text, it is narrative.

Return JSON: {"route": "numeric" or "narrative", "reason": "<one short sentence>"}"""


def route(question, log=None, model=None, post=None):
    """{"route": "typed" | "agent", "why": str}"""
    if not guards.companies_in(question):
        return {"route": "agent", "why": "no covered company named; the agent asks which one is meant"}
    if ADVICE_OR_FORECAST.search(question):
        return {"route": "typed", "why": "advice or forecast request; the typed engine declines it with a reason"}
    log = log or llm.CallLog()
    kw = {"post": post} if post else {}
    text = llm.chat([{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}],
                    "router", log, model=model, fmt="json", **kw)
    out = llm.parse_json(text) or {}
    if out.get("route") == "narrative":
        return {"route": "agent", "why": "narrative: " + str(out.get("reason") or "")}
    return {"route": "typed", "why": ("numeric: " + str(out.get("reason") or "")) if out.get("route") == "numeric"
            else "unreadable router reply; defaulting to the typed engine"}
