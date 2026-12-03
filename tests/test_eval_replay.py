"""Regression gate: the frozen test run's plans, re-executed by the current engine (no model)."""
from pathlib import Path

import pytest

from secqa import config
from secqa.evaluation import replay_gate

REPLAY_RAW = Path(__file__).parent / "fixtures" / "replay" / "raw"


@pytest.fixture(scope="module")
def result():
    mp = pytest.MonkeyPatch()
    mp.setattr(config, "RAW", REPLAY_RAW)
    try:
        yield replay_gate.replay()
    finally:
        mp.undo()


def test_every_changed_verdict_is_declared(result):
    exp = replay_gate.expected()
    assert {k: v["now"] for k, v in result["changes"].items()} == {k: v["now"] for k, v in exp.items()}, (
        "an answer of the frozen test set changed; fix the regression or declare it, with its cause, in "
        + replay_gate.EXPECTED)


def test_execution_score_does_not_drop(result):
    assert result["n"] == 160 and result["frozen_correct"] == 157
    assert result["correct"] >= result["frozen_correct"] - len(replay_gate.expected())
