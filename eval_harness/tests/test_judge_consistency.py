"""
Judge consistency sanity check.

Before trusting judge
scores in the scorecard, run the same case through the judge 3–5 times and
confirm the score doesn't swing by more than ~1.0 across runs. A wildly
inconsistent judge is worse than no judge.

This file provides a `judge_variance()` helper that does the repeats and reports
the per-criterion spread, plus unit tests that:
  1. Verify the variance helper computes the spread correctly on a stub.
  2. Verify `model_family()` derives the family used by the exclusion rule.
  3. Verify the family-exclusion rule raises on a collision and passes on a
     cross-family judge/evaluated pair.

The live 3–5× repeat requires a real judge endpoint (JUDGE_API_KEY) and is run
manually, not in CI — see README.
"""
from __future__ import annotations

import statistics
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from eval_harness import judge_scorer
from eval_harness.judge_scorer import CHESS_CRITERIA, JudgeFamilyConflict, model_family


def judge_variance(
    judge_fn,
    output: str,
    case: dict,
    *,
    repeats: int = 5,
) -> dict[str, dict[str, float]]:
    """
    Run [judge_fn] (a callable matching judge_scorer.judge's signature)
    [repeats] times on the same case and report per-criterion stats.

    Returns {criterion: {"mean": float, "stdev": float, "spread": float}} where
    spread is max−min. A spread > 1.0 is the "don't trust this judge" signal.
    """
    per_criterion: dict[str, list[float]] = {c: [] for c in CHESS_CRITERIA}
    for _ in range(repeats):
        verdicts = judge_fn(output, case)
        for v in verdicts:
            per_criterion[v.key].append(v.score)
    return {
        c: {
            "mean": statistics.mean(scores),
            "stdev": statistics.pstdev(scores) if len(scores) > 1 else 0.0,
            "spread": max(scores) - min(scores) if scores else 0.0,
        }
        for c, scores in per_criterion.items()
        if scores
    }


# --- tests ------------------------------------------------------------------


def test_model_family_extracts_leading_alpha():
    assert model_family("glm-5.2") == "glm"
    assert model_family("claude-sonnet-4-5") == "claude"
    assert model_family("gpt-4o") == "gpt"
    assert model_family("llama3") == "llama"


def test_model_family_handles_edge_cases():
    assert model_family("") == "unknown"
    assert model_family("123-abc") == "unknown"


def test_judge_variance_reports_spread_on_stub():
    """The variance helper correctly detects an inconsistent stub judge."""
    # A stub judge that returns different scores each call (inconsistent).
    call_count = {"n": 0}
    flaky_scores = [5.0, 3.0, 4.0, 2.0, 5.0]

    def flaky_judge(output, case, **kwargs):
        score = flaky_scores[call_count["n"] % len(flaky_scores)]
        call_count["n"] += 1
        return [judge_scorer.JudgeVerdict(c, score >= 3.0, f"stub {score}", score) for c in CHESS_CRITERIA]

    stats = judge_variance(flaky_judge, "test output", {"input": {}}, repeats=5)
    # Spread should be 3.0 (max 5 - min 2) — well above the 1.0 trust threshold.
    for crit_stats in stats.values():
        assert crit_stats["spread"] == 3.0
        assert crit_stats["stdev"] > 0


def test_judge_variance_reports_zero_spread_on_consistent_stub():
    """A perfectly consistent stub judge reports zero spread."""

    def consistent_judge(output, case, **kwargs):
        return [judge_scorer.JudgeVerdict(c, True, "stub", 4.0) for c in CHESS_CRITERIA]

    stats = judge_variance(consistent_judge, "test", {"input": {}}, repeats=5)
    for crit_stats in stats.values():
        assert crit_stats["spread"] == 0.0
        assert crit_stats["mean"] == 4.0


def _glm_judge(monkeypatch) -> list[str]:
    """A GLM judge whose API call is replaced, so no test touches the network.
    Returns the list its prompts are added to."""
    prompts: list[str] = []

    def fake_call(prompt: str, api_key: str) -> str:
        prompts.append(prompt)
        return "{}"

    monkeypatch.setattr(judge_scorer, "JUDGE_MODEL", "glm-5.2")
    monkeypatch.setattr(judge_scorer, "_call_judge", fake_call)
    monkeypatch.setenv("JUDGE_API_KEY", "fake-key-for-test")
    return prompts


def test_family_exclusion_rule_collides_on_same_family(monkeypatch):
    """judge() refuses, before any API call, when judge and evaluated share a family."""
    prompts = _glm_judge(monkeypatch)
    with pytest.raises(JudgeFamilyConflict, match="glm"):
        judge_scorer.judge("output", {"input": {}}, evaluated_model="glm-4.6")
    assert prompts == []


def test_family_exclusion_rule_passes_on_cross_family(monkeypatch):
    """judge() goes on to call the judge model when the families differ."""
    prompts = _glm_judge(monkeypatch)
    judge_scorer.judge("output", {"input": {}}, evaluated_model="claude-sonnet-4-5")
    assert len(prompts) == 1


def test_family_exclusion_skipped_without_evaluated_model(monkeypatch):
    """judge() with no evaluated_model skips the exclusion check (back-compat)."""
    prompts = _glm_judge(monkeypatch)
    judge_scorer.judge("output", {"input": {}}, evaluated_model=None)
    assert len(prompts) == 1


# --- rubric-profile selection (domain-aware judge) -------------------------


def test_chess_rubric_selects_chess_profile():
    """A chess rubric path routes to the chess criteria + prompt builder."""
    from pathlib import Path

    profile = judge_scorer._profile_for_rubric(Path("eval_harness/rubric-chess.md"))
    assert profile.criteria == judge_scorer.CHESS_CRITERIA
    assert "grounding" in profile.criteria
    assert "reasoning_quality" in profile.criteria


def test_default_rubric_is_chess():
    assert judge_scorer._profile_for_rubric(None).criteria == judge_scorer.CHESS_CRITERIA


def test_unknown_rubric_is_rejected():
    """A new skill must register a profile, not be graded with chess criteria."""
    from pathlib import Path

    with pytest.raises(ValueError):
        judge_scorer._profile_for_rubric(Path("rubric-other.md"))


def test_chess_prompt_injects_correct_answer():
    """The chess judge prompt grades against the case's correctAnswer."""
    case = {
        "input": {"fen": "8/8/8/8/8/8/8/8 w - -", "question": "Find best move."},
        "correctAnswer": "e2e4",
    }
    prompt = judge_scorer._build_chess_prompt("RUBRIC", "FINAL ANSWER: e2e4", case)
    assert "e2e4" in prompt and "Ground-truth correct answer" in prompt
    assert "chess-coaching answer" in prompt
    # Judge is asked for the chess keys only.
    assert '"grounding"' in prompt and '"reasoning_quality"' in prompt
