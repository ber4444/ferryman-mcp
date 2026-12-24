"""Tests for compare_repeats.py: averaging over runs and the paired test."""
from __future__ import annotations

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
