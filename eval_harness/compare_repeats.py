"""
Compare two versions that were each run several times.

    python eval_harness/compare_repeats.py \\
        --before eval_harness/runs/nl2sql/heldout-before-gemini-*.json \\
        --after  eval_harness/runs/nl2sql/heldout-after-gemini-*.json

A model answers differently each time, so one run per version can move several
points by chance. This averages each question over its runs, then asks how often
a gap this large would appear if "before" and "after" were swapped at random for
each question (a paired sign-flip test). The question is the unit, not the run:
three runs of 100 questions are not 300 independent questions.

To compare two models, pick the provider when a file holds several, and name the
check. Cases that check doesn't apply to are left out:

    python eval_harness/compare_repeats.py --key exactMove \\
        --before old-*.json --before-provider hf-llama \\
        --after  new-*.json --after-provider deepinfra

An errored row counts as a miss. The error counts are printed, so check that
they are zero before quoting the result.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

RESAMPLES = 20_000


def _passed(row: dict, key: str) -> bool:
    return any(s["key"] == key and s["passed"] for s in row["rule_scores"])


def passes_by_case(runs: list[list[dict]], key: str) -> dict[str, float]:
    """Share of runs in which each case passed. Every run must cover the same cases."""
    ids = [sorted(r["id"] for r in run) for run in runs]
    if len(set(ids[0])) != len(ids[0]):
        raise ValueError("a run has the same case twice; pick one provider")
    if any(i != ids[0] for i in ids):
        raise ValueError("the runs do not cover the same cases")
    totals = dict.fromkeys(ids[0], 0)
    for run in runs:
        for r in run:
            totals[r["id"]] += _passed(r, key)
    return {case: n / len(runs) for case, n in totals.items()}


def inapplicable_cases(runs: list[list[dict]], key: str) -> set[str]:
    """Cases that were scored, but never by this check. A case that only ever
    errored has no scores at all, so it stays in and counts as a miss."""
    scored = {r["id"] for run in runs for r in run if r["rule_scores"]}
    applicable = {r["id"] for run in runs for r in run if any(s["key"] == key for s in r["rule_scores"])}
    return scored - applicable


def _mean(runs: list[list[dict]], field: str) -> float | None:
    values = [r[field] for run in runs for r in run if r.get(field) is not None]
    return sum(values) / len(values) if values else None


def paired_test(before: dict[str, float], after: dict[str, float], seed: int = 0) -> dict[str, float]:
    """Mean change in points, its 95% bootstrap interval, and a two-sided p-value."""
    if before.keys() != after.keys():
        raise ValueError("before and after do not cover the same cases")
    diffs = [after[c] - before[c] for c in sorted(before)]
    n, observed = len(diffs), abs(sum(diffs))
    moved = [d for d in diffs if d]
    rng = random.Random(seed)
    as_large = sum(
        abs(sum(d if rng.random() < 0.5 else -d for d in moved)) >= observed - 1e-9 for _ in range(RESAMPLES)
    )
    means = sorted(100 * sum(rng.choices(diffs, k=n)) / n for _ in range(RESAMPLES))
    return {
        "change": 100 * sum(diffs) / n,
        "low": means[int(0.025 * RESAMPLES)],
        "high": means[int(0.975 * RESAMPLES)],
        "p": (as_large + 1) / (RESAMPLES + 1),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare two versions that were each run several times.")
    parser.add_argument("--before", nargs="+", type=Path, required=True)
    parser.add_argument("--after", nargs="+", type=Path, required=True)
    parser.add_argument("--before-provider", help="use only this provider's rows")
    parser.add_argument("--after-provider", help="use only this provider's rows")
    parser.add_argument("--key", default="executionAccuracy", help="the check to compare")
    args = parser.parse_args(argv)

    sides = {}
    for label, paths, provider in (
        ("before", args.before, args.before_provider),
        ("after", args.after, args.after_provider),
    ):
        sides[label] = [
            [r for r in json.loads(p.read_text()) if provider is None or r["provider"] == provider] for p in paths
        ]
        if not all(sides[label]):
            parser.error(f"a {label} file has no rows for provider {provider!r}")
    skip = inapplicable_cases(sides["before"] + sides["after"], args.key)

    means = {}
    for label, all_rows in sides.items():
        runs = [[r for r in run if r["id"] not in skip] for run in all_rows]
        if not runs[0]:
            parser.error(f"no case is scored by {args.key!r}")
        means[label] = passes_by_case(runs, args.key)
        scores = [sum(_passed(r, args.key) for r in run) for run in runs]
        errors = sum(bool(r["error"]) for run in runs for r in run)
        average = 100 * sum(means[label].values()) / len(means[label])
        print(f"{label:>6}: {average:.1f}%  runs {scores} of {len(runs[0])}, {errors} errors")
        latency, cost = _mean(runs, "latency_ms"), _mean(runs, "estimated_cost_usd")
        if latency is not None and cost is not None:
            print(f"        average {latency / 1000:.1f} s and ${cost:.6f} per question")
    t = paired_test(means["before"], means["after"])
    print(f"change: {t['change']:+.1f} points (95% interval {t['low']:+.1f} to {t['high']:+.1f}), p = {t['p']:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
