"""Tests for compare_repeats.py: averaging over runs and the paired test."""
from __future__ import annotations

import json

import pytest

from eval_harness import compare_repeats as cr


def _run(**passed: bool) -> list[dict]:
    return [{"id": c, "error": None, "rule_scores": [{"key": "k", "passed": p}]} for c, p in passed.items()]


def test_each_case_is_averaged_over_its_runs():
    assert cr.passes_by_case([_run(a=True, b=False), _run(a=False, b=False)], "k") == {"a": 0.5, "b": 0.0}


def test_runs_over_different_cases_are_rejected():
    with pytest.raises(ValueError):
        cr.passes_by_case([_run(a=True), _run(b=True)], "k")
    with pytest.raises(ValueError):
        cr.paired_test({"a": 1.0}, {"b": 1.0})


def test_no_change_is_not_significant_and_a_consistent_gain_is():
    zero = {str(i): 0.0 for i in range(100)}
    assert cr.paired_test(zero, zero)["p"] == 1.0
    gain = cr.paired_test(zero, {c: float(int(c) < 12) for c in zero})
    assert gain["change"] == pytest.approx(12) and gain["p"] < 0.01 and gain["low"] > 0


def test_a_small_mixed_change_is_not_significant():
    before = {str(i): float(i < 3) for i in range(100)}
    after = {str(i): float(3 <= i < 8) for i in range(100)}  # 5 fixed, 3 broke
    assert cr.paired_test(before, after)["p"] > 0.3


def test_a_run_holding_two_providers_is_rejected():
    with pytest.raises(ValueError, match="twice"):
        cr.passes_by_case([_run(a=True) + _run(a=False)], "k")


def test_cases_the_check_does_not_apply_to_are_left_out_but_errors_are_not():
    other = {"id": "other", "error": None, "rule_scores": [{"key": "x", "passed": True}]}
    errored = {"id": "errored", "error": "blank", "rule_scores": []}
    assert cr.inapplicable_cases([[*_run(a=True), other, errored]], "k") == {"other"}


def test_main_compares_one_provider_from_each_side(tmp_path, capsys):
    def write(name: str, **by_provider: bool) -> str:
        rows = [
            {**_run(a=passed)[0], "provider": p, "latency_ms": 2000, "estimated_cost_usd": 0.001}
            for p, passed in by_provider.items()
        ]
        path = tmp_path / name
        path.write_text(json.dumps(rows))
        return str(path)

    args = ["--before", write("b.json", old=False, noise=True), "--after", write("a.json", new=True), "--key", "k"]
    assert cr.main([*args, "--before-provider", "old", "--after-provider", "new"]) == 0
    out = capsys.readouterr().out
    assert "before: 0.0%" in out and "after: 100.0%" in out
    assert "average 2.0 s and $0.001000 per question" in out
    with pytest.raises(SystemExit):
        cr.main([*args, "--before-provider", "missing"])
