import asyncio
import importlib.util

import pytest

from secqa import mcp_server


@pytest.fixture(autouse=True)
def fresh_engine():
    mcp_server._engine.cache_clear()
    from secqa import typed_answer
    typed_answer._engine.cache_clear()
    yield


def test_list_metrics_describes_the_plan_language():
    m = mcp_server.list_metrics()
    ids = {x["id"] for x in m["metrics"]}
    assert {"revenue", "operating_income", "gross_margin"} <= ids
    assert any("EBITDA" in o["name"] for o in m["out_of_scope"])
    assert "fact_lookup" in m["plan_format"]


def test_run_plan_returns_the_fact_and_filing():
    r = mcp_server.run_plan({"intent": "fact_lookup", "metric": "revenue", "companies": ["NVDA"], "periods": ["FY2024"]})
    assert r["outcome"] == "answer" and r["result"]["value"] == 60922000000
    e = r["evidence"][0]
    assert e["concept"] == "Revenues" and e["period_end"] == "2024-01-28"
    assert e["filing_url"].startswith("https://www.sec.gov/Archives/edgar/data/1045810/")


def test_run_plan_flags_mismatched_fiscal_years():
    r = mcp_server.run_plan('{"intent": "cross_company_comparison", "metric": "operating_income", '
                            '"companies": ["AAPL", "NVDA"], "periods": ["FY2024"]}')
    assert "period_mismatch" in {w["code"] for w in r["warnings"]}


def test_run_plan_refuses_out_of_range_and_rejects_bad_plans():
    assert mcp_server.run_plan({"intent": "fact_lookup", "metric": "revenue", "companies": ["AAPL"],
                                "periods": ["FY2019"]})["outcome"] == "out_of_range"
    bad = mcp_server.run_plan({"intent": "fact_lookup", "metric": "revenue", "companies": ["TSLA"], "periods": ["FY2024"]})
    assert bad["error"] == "plan does not match the schema" and bad["details"]


@pytest.mark.skipif(importlib.util.find_spec("mcp") is None, reason="mcp not installed")
def test_server_exposes_read_only_tools():
    server = mcp_server.build_server()
    tools = {t.name: t for t in asyncio.run(server.list_tools())}
    assert set(tools) == {"list_metrics", "run_plan", "ask"}
    assert all(t.annotations.read_only_hint for t in tools.values())
