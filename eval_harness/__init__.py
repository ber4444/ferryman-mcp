"""
Ferryman eval harness.

A Python package that scores a ferryman skill against a human-authored golden
set. Two scorer layers:

  * chess_scorers.py, nl2sql_scorers.py — deterministic checks, one module per
    skill (right move, right rows, no forbidden claims).
  * judge_scorer.py — an LLM-as-judge on the subjective criteria a rule can't
    check (specificity, grounding, tone).

run_scorecard.py runs the full golden set through invoke.py, applies the
scorers, and writes a scorecard (rule-based by default; --judge adds the
judge layer; --all-providers runs the matrix across configured providers).
"""

__version__ = "0.1.0"
