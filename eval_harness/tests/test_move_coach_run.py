"""
Hermetic tests for judge_move_coach_run.py. No network, no API keys: the judge
call is replaced where a test reaches it.

The row shapes are verbatim from the 2026-08-15 Pixel 10 Pro XL run.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from eval_harness import judge_move_coach_run as judge


def _row(**over):
    row = {
        "caseId": "opening-001",
        "isFallbackGolden": False,
        "factsPopulated": True,
        "tags": ["opening", "develops"],
        "moveDisplay": "Nh3",
        "deterministicExplanation": "It drops your winning chances by 7%. e4 was stronger.",
        "moveClassName": "INACCURACY",
        "motifs": ["develops"],
        "winPercentLost": 7.5,
        "betterMoveDisplay": "e4",
        "rawOutput": "Nh3 develops the knight but drops your winning chances by 7%.",
    }
    row.update(over)
    return row


def test_facts_block_states_a_loss_as_a_loss():
    """`winPercentLost` is positive-means-lost. Phrasing it as "changed by X%" had the judge read
    a loss as a gain, and call a correct "drops your winning chances by 3%" a contradiction of the
    facts it was given."""
    assert "cost the player 7.5%" in judge._facts_block(_row())
    assert "gained the player 2.0%" in judge._facts_block(_row(winPercentLost=-2.0))


def test_facts_block_says_no_reason_is_given_for_the_engines_move():
    """The assessment knows the engine chose a move, never why. The judge has to be told that, or
    it cannot tell an invented rationale from a withheld one."""
    assert "no reason for this preference is given" in judge._facts_block(_row())


def test_rows_with_nothing_to_compare_are_never_judged(monkeypatch):
    """A placeholder run's rows read exactly like real ones: fluent text about a position the model
    was told nothing about. The chess app marks them so they can't be graded by accident, and a row
    with no answer has nothing to grade."""

    def boom(prompt, api_key):
        raise AssertionError("this row must not reach the judge")

    monkeypatch.setattr(judge, "_call_judge", boom)
    for over in ({"factsPopulated": False}, {"isFallbackGolden": True}, {"rawOutput": None}, {"rawOutput": " \n"}):
        assert judge.judge_row(_row(**over), "fake-key", 0) is None, over
