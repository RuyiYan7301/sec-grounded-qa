from pathlib import Path

from secqa.evaluation.export_table import build_rows, expected, why_wrong

ROOT = Path(__file__).resolve().parents[1]


def test_expected_reads_gold_result():
    item = {"gold_result": {"outcome": "answer", "vals": [96995000000, 1689000000], "difference": 95306000000},
            "required_warnings": ["period_mismatch"]}
    assert expected(item) == "answer: $96,995M, $1,689M (difference $95,306M); warnings: period_mismatch"
    assert expected({"gold_result": {"outcome": "not_reported"}}) == "not_reported"


def test_why_wrong_names_a_stated_figure_and_missing_warning():
    score = {"path": "refusal", "appropriate_refusal": False, "detail": {"financial_numbers": [7.6e9]}}
    assert why_wrong(score, "not_reported") == "stated a figure; expected not_reported"
    score = {"path": "canonical", "concept": "canonical",
             "detail": {"canonical": {"missing": [], "warnings_missing": ["period_mismatch"]}}}
    assert why_wrong(score, "answer") == "missing warning: period_mismatch"


def test_table_matches_frozen_scores():
    rows = build_rows(ROOT)
    assert len(rows) == 160
    assert sum(r["v02_correct"] == "yes" for r in rows) == 145
    assert sum(r["v01_correct"] == "yes" for r in rows) == 71
    assert all(r["v02_note"] for r in rows if r["v02_correct"] == "no")
    assert all(r["v01_note"] for r in rows if r["v01_correct"] == "no")
