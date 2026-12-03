"""MCP server: the typed engine as tools for any MCP client (Claude Desktop, Claude Code, Cursor, ...).

Existing EDGAR MCP servers hand the client raw filings or statement tables. This one hands it the typed engine:
the client's model writes a typed plan (the same JSON the local planner writes), and code here resolves each
filer's XBRL concept, aligns fiscal periods, tracks restatements, computes, and returns the result with the fact,
filing and warnings behind every number. `run_plan` calls no model at all.

Tools:
    list_metrics   the 28 metrics a plan may use, with formulas, aliases and allowed operations; what is out of scope
    run_plan       execute a typed plan: result, evidence (concept, period, value, filing link), warnings
    ask            the full product path (router, typed engine or retrieval agent); needs the local model

    secqa mcp                      # stdio, for desktop clients
    secqa mcp --http --port 8765   # streamable HTTP

Client config (Claude Desktop / Claude Code):  {"command": "secqa", "args": ["mcp"]}
"""
import json
from functools import lru_cache

from . import config

INSTRUCTIONS = """Answers questions about the annual 10-K figures of Apple, Microsoft, Nvidia, Oracle, Cisco, Broadcom,
Intel and AMD, fiscal years 2023-2025, with every number traced to the XBRL fact and filing it came from.

Prefer run_plan: call list_metrics once, write a typed plan, and report the returned figures together with their
warnings (period_mismatch, restated, scope, ...), which describe real caveats in the data. A refusal outcome
(not_reported, out_of_ontology, out_of_range, unsupported_operation) is an answer: do not replace it with a figure
from elsewhere. Do not give investment advice or forecasts."""

PLAN_HELP = """A typed plan is one JSON object, either
  {"intent": ..., "metric": <metric id from list_metrics>, "companies": [1-2 tickers], "periods": ["FY2024", ...]}
with intent one of fact_lookup, multi_period_lookup, cross_company_comparison, absolute_change, percent_change,
percentage_point_change, ratio, restated_value_lookup; or a refusal {"refuse": <reason>, "reason": "..."}.
Tickers: AAPL, MSFT, NVDA, ORCL, CSCO, AVGO, INTC, AMD. Periods are fiscal years (Nvidia's FY2025 ended January 2025)."""


@lru_cache(maxsize=1)
def _engine():
    from .typed_answer import _engine as typed_engine
    return typed_engine()


def filing_url(ticker, accession):
    from .edgar import FILERS
    if not accession or ticker not in FILERS:
        return None
    return (f"https://www.sec.gov/Archives/edgar/data/{FILERS[ticker]}/{accession.replace('-', '')}/"
            f"{accession}-index.htm")


def list_metrics():
    """Metric ids a typed plan may use (with display name, unit, formula for derived metrics, aliases and allowed
    operations), and the frequently asked metrics that are out of scope, with the reason."""
    onto, _ = _engine()
    out = []
    for group in ("metrics", "derived_metrics"):
        for mid, m in onto[group].items():
            out.append({"id": mid, "name": m.get("display_name"), "unit": m.get("unit_type"),
                        "derived": group == "derived_metrics", "formula": m.get("formula"),
                        "aliases": m.get("aliases", [])[:8], "allowed_operations": m.get("allowed_operations", [])})
    return {"metrics": out, "out_of_scope": onto.get("out_of_ontology", []), "plan_format": PLAN_HELP}


def run_plan(plan, question=""):
    """Execute a typed plan with no model call. Returns outcome, result, evidence and warnings, or schema errors."""
    from .engine import execute
    from .engine import plan as planner
    if isinstance(plan, str):
        try:
            plan = json.loads(plan)
        except json.JSONDecodeError as e:
            return {"error": f"plan is not JSON: {e}", "plan_format": PLAN_HELP}
    errors = planner.validate(plan)
    if errors:
        return {"error": "plan does not match the schema", "details": errors[:5], "plan_format": PLAN_HELP}
    onto, src = _engine()
    r = execute.execute(plan, question, src, onto)
    evidence = [{"ticker": e.get("ticker"), "metric": e.get("metric"), "fiscal_year": e.get("fy"),
                 "concept": e.get("concept"), "value": e.get("value"), "unit": e.get("unit"),
                 "period_start": e.get("period_start"), "period_end": e.get("period_end"),
                 "accession": e.get("accession"), "filed": e.get("filed"),
                 "filing_url": filing_url(e.get("ticker"), e.get("accession")),
                 "first_reported_accession": e.get("first_accession"), "other_values": e.get("other_values")}
                for e in r.get("evidence", [])]
    return {"outcome": r.get("outcome"), "reason": r.get("reason"), "result": r.get("result"),
            "evidence": evidence, "warnings": r.get("warnings", [])}


def ask(question, company=None, fiscal_year=None):
    """Answer a question end to end (router, typed engine or retrieval agent) with the local model."""
    from . import guards, response
    try:
        a = response.ask(question, company=company, fiscal_year=fiscal_year)
    except guards.InputError as e:
        return {"status": "declined", "answer": str(e)}
    d = a.to_dict()
    return {k: d[k] for k in ("answer", "status", "status_label", "status_text", "facts", "sources", "warnings", "mode")}


def build_server():
    from mcp.server.mcpserver import MCPServer
    from mcp.types import ToolAnnotations

    from . import __version__
    server = MCPServer(name="secqa", title="SEC 10-K typed engine", instructions=INSTRUCTIONS, version=__version__)
    ro = ToolAnnotations(read_only_hint=True, open_world_hint=False)
    server.tool(annotations=ro)(list_metrics)
    server.tool(annotations=ro)(run_plan)
    server.tool(annotations=ro)(ask)
    return server


def main(http=False, port=8765):
    if not (config.RAW / "companyfacts_AAPL.json").exists():
        raise SystemExit(f"No SEC data in {config.RAW}. Run `secqa setup` first.")
    server = build_server()
    if http:
        server.run("streamable-http", port=port)
    else:
        server.run("stdio")
