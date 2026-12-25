"""
Tests for the runner (run_scorecard.py): per-case exception isolation, provider
ordering, incremental writes, and token-based cost estimation. These are
hermetic — no live ferry binary, no API keys — by monkeypatching run_one so it
returns canned CaseResults or raises.
"""
from __future__ import annotations

import json
import sys
import time
from dataclasses import asdict
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from eval_harness import invoke as invoke_mod
from eval_harness import run_scorecard, tag_derivation
from eval_harness.run_scorecard import CaseResult


def _stub_result(case_id: str, provider: str) -> CaseResult:
    return CaseResult(
        id=case_id,
        input={"fen": "X", "question": "Y"},
        provider=provider,
        model="stub",
        output="stub output",
    )


# --- per-case exception isolation -------------------------------------------


def test_run_all_continues_when_one_case_raises(monkeypatch):
    """An exception from run_one must not abort the batch — it becomes an error CaseResult."""

    def flaky_run_one(case, provider, mode, spec=None):
        if case["id"] == "case-002":
            raise RuntimeError("simulated timeout")
        return _stub_result(case["id"], provider or "unknown")

    monkeypatch.setattr(run_scorecard, "run_one", flaky_run_one)
    monkeypatch.setattr(run_scorecard, "_THROTTLE_SECONDS", 0.0)

    golden = [{"id": f"case-00{i}"} for i in range(1, 4)]
    results = run_scorecard.run_all(golden, providers=["zai-glm"], mode="subprocess")

    assert len(results) == 3, "all three cases should produce a result"
    assert results[1].error and "simulated timeout" in results[1].error
    assert results[1].output == ""
    assert results[0].error is None and results[2].error is None


def test_parallel_jobs_keep_case_order_and_isolation(monkeypatch):
    def run(case, provider, mode, spec=None):
        time.sleep(0.03 if case["id"] == "c0" else 0)  # first case finishes last
        if case["id"] == "c2":
            raise RuntimeError("boom")
        return _stub_result(case["id"], provider)

    monkeypatch.setattr(run_scorecard, "run_one", run)
    results = run_scorecard.run_all([{"id": f"c{i}"} for i in range(5)], providers=["gemini"], mode="x", jobs=4)
    assert [r.id for r in results] == ["c0", "c1", "c2", "c3", "c4"]
    assert [bool(r.error) for r in results] == [False, False, True, False, False]


# --- provider ordering ------------------------------------------------------


def test_order_providers_puts_deepinfra_first_gemini_last():
    """--all-providers should run deepinfra, then gemini."""
    providers = run_scorecard.enumerate_providers()  # config order: gemini, deepinfra
    ordered = run_scorecard.order_providers(providers)
    assert ordered == ["deepinfra", "gemini"]


def test_order_providers_appends_unknowns():
    ordered = run_scorecard.order_providers(["gemini", "newco", "deepinfra"])
    assert ordered[:2] == ["deepinfra", "gemini"]
    assert ordered[2] == "newco"  # unknown provider kept, at the end


# --- incremental writes -----------------------------------------------------


def test_run_all_calls_on_provider_done_after_each_provider(monkeypatch):
    """The incremental-save callback fires once per provider with accumulated results."""
    monkeypatch.setattr(run_scorecard, "run_one", lambda c, p, m, spec=None: _stub_result(c["id"], p or "unknown"))
    monkeypatch.setattr(run_scorecard, "_THROTTLE_SECONDS", 0.0)

    golden = [{"id": "case-001"}, {"id": "case-002"}]
    snapshots: list[int] = []

    def on_done(so_far: list[CaseResult]) -> None:
        snapshots.append(len(so_far))

    run_scorecard.run_all(
        golden,
        providers=["deepinfra", "zai-glm", "gemini"],
        mode="subprocess",
        on_provider_done=on_done,
    )

    # After provider 1 (deepinfra): 2 results. After provider 2 (zai): 4. After 3 (gemini): 6.
    assert snapshots == [2, 4, 6]


# --- token-based cost estimation -------------------------------------------


_PRICING = {
    "zai-glm": {
        "inputPricePerMillionTokens": 1.0,
        "outputPricePerMillionTokens": 4.0,
        "dateChecked": "2026-07-15",
    },
}


def _invocation(*, input_tokens=None, output_tokens=None, input_chars=0, output_chars=0, provider="zai-glm"):
    return invoke_mod.InvocationResult(
        output="",
        provider=provider,
        model="m",
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_chars=input_chars,
        output_chars=output_chars,
    )


def test_estimate_cost_uses_real_tokens_when_present():
    """Real usage token counts produce an exact cost (no chars/4 estimate)."""
    result = _invocation(input_tokens=1000, output_tokens=500, input_chars=99999, output_chars=99999)
    cost = run_scorecard.estimate_cost(result, _PRICING)
    # 1000 * 1.0/M + 500 * 4.0/M = 0.001 + 0.002 = 0.003
    assert cost == 0.003


def test_estimate_cost_falls_back_to_chars_when_tokens_absent():
    """Without real tokens, cost is the chars/4 estimate."""
    result = _invocation(input_chars=400, output_chars=800)  # -> 100 / 200 tokens
    cost = run_scorecard.estimate_cost(result, _PRICING)
    # 100 * 1.0/M + 200 * 4.0/M = 0.0001 + 0.0008 = 0.0009
    assert cost == 0.0009


def test_estimate_cost_returns_none_when_provider_unpriced():
    """A provider absent from pricing.json has no cost."""
    result = _invocation(provider="unpriced", input_tokens=10, output_tokens=10)
    assert run_scorecard.estimate_cost(result, _PRICING) is None


def test_estimate_cost_real_tokens_override_chars_even_if_both_set():
    """When real tokens are present they win regardless of char counts."""
    real = _invocation(input_tokens=10, output_tokens=10, input_chars=4000, output_chars=4000)
    cost_real = run_scorecard.estimate_cost(real, _PRICING)
    assert cost_real == 0.00005  # 10*1.0/M + 10*4.0/M = 0.00001 + 0.00004


# --- multi-skill harness (--skill / SkillSpec) -----------------------------


def test_get_skill_spec_default_is_chess():
    """No skill name resolves to chess-opening-coach."""
    spec = run_scorecard.get_skill_spec(None)
    assert spec.name == "chess-opening-coach"
    assert spec.skill_id == "chess-opening-coach"


def test_get_skill_spec_chess_resolves_separate_outputs():
    """The chess spec has its own golden set, scorer, and scorecard paths."""
    spec = run_scorecard.get_skill_spec("chess-opening-coach")
    assert spec.skill_id == "chess-opening-coach"
    assert spec.golden_path.name == "chess_golden.json"
    assert spec.scorecard_md.name == "scorecard-chess.md"
    assert spec.rubric_path is not None and spec.rubric_path.name == "rubric-chess.md"


def test_run_one_passes_skill_id_to_invoke(monkeypatch):
    """run_one must invoke the skill named by the spec, not the hardcoded default."""
    captured: dict[str, str] = {}

    def fake_invoke(skill_input, *, skill="", provider=None, mode="auto", **kw):
        captured["skill"] = skill
        return invoke_mod.InvocationResult(output="FINAL ANSWER: e2e4", provider="x", model="m")

    monkeypatch.setattr(invoke_mod, "invoke", fake_invoke)
    case = {
        "id": "t1",
        "input": {"fen": "..."},
        "correctAnswer": "e2e4",
        "answerFormat": "uci",
    }
    run_scorecard.run_one(case, provider=None, mode="subprocess", spec=run_scorecard.get_skill_spec("chess-opening-coach"))
    assert captured["skill"] == "chess-opening-coach"


# --- judge is skipped on errored cases -------------------------------------


def test_run_all_skips_judge_on_errored_case(monkeypatch):
    """A case that errors must not be sent to the judge (empty output, wasted call)."""

    def flaky_run_one(case, provider, mode, spec=None):
        if case["id"] == "case-err":
            raise RuntimeError("simulated timeout")
        return _stub_result(case["id"], provider or "unknown")

    monkeypatch.setattr(run_scorecard, "run_one", flaky_run_one)
    monkeypatch.setattr(run_scorecard, "_THROTTLE_SECONDS", 0.0)

    # If the judge were called for the errored case, this would raise.
    def boom_judge(case_result, case, spec=None):
        assert case_result.error is None, "judge must never see an errored case"
        return [{"key": "specificity", "passed": True, "reason": "ok"}]

    monkeypatch.setattr(run_scorecard, "_judge_if_available", boom_judge)

    golden = [{"id": "case-ok"}, {"id": "case-err"}]
    results = run_scorecard.run_all(golden, providers=["zai-glm"], mode="subprocess", use_judge=True)

    ok, err = results[0], results[1]
    assert ok.judge_scores and ok.judge_scores[0]["key"] == "specificity"
    # Errored case got a skip marker, not a real judge verdict.
    assert err.error and err.judge_scores == [
        {"key": "_judge", "passed": False, "reason": f"skipped — case errored: {err.error}"}
    ]


# --- --rescore-judge (re-judge captured outputs without provider re-spend) ---


def _result_with_output(case_id: str, output: str, *, rule_scores=None, judge_scores=None) -> CaseResult:
    return CaseResult(
        id=case_id,
        input={"fen": "...", "question": "Find the best move for the side to move."},
        provider="deepinfra",
        model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
        output=output,
        rule_scores=rule_scores or [{"key": "exactMove", "passed": True, "reason": "ok"}],
        judge_scores=judge_scores or [{"key": "_judge", "passed": False, "reason": "old run"}],
    )


def test_load_results_round_trips_case_result(tmp_path):
    """load_results reconstructs CaseResult objects from a written scorecard JSON."""
    original = [_result_with_output("c1", "output one"), _result_with_output("c2", "output two")]
    path = tmp_path / "scorecard.json"
    path.write_text(json.dumps([asdict(r) for r in original]))

    loaded = run_scorecard.load_results(path)
    assert len(loaded) == 2
    assert loaded[0].id == "c1" and loaded[0].output == "output one"
    assert loaded[1].id == "c2" and loaded[1].output == "output two"
    # Non-str fields round-trip too.
    assert loaded[0].model == original[0].model
    assert loaded[0].rule_scores == original[0].rule_scores


def test_rescore_judge_recomputes_only_judge_scores(monkeypatch):
    """rescore_judge must preserve rule_scores/latency/cost and replace only judge_scores."""
    results = [_result_with_output("c1", "FINAL ANSWER: e2e4", rule_scores=[{"key": "exactMove", "passed": True, "reason": "matches"}])]
    original_rule = results[0].rule_scores

    def fake_judge(case_result, case, spec=None):
        return [{"key": "specificity", "passed": True, "reason": "re-judged"}]

    monkeypatch.setattr(run_scorecard, "_judge_if_available", fake_judge)
    rescored = run_scorecard.rescore_judge(results)

    assert rescored[0].rule_scores == original_rule  # untouched
    assert rescored[0].judge_scores[0]["reason"] == "re-judged"  # replaced


def test_rescore_judge_calls_judge_not_skips(monkeypatch):
    """rescore_judge must actually invoke the judge path (not silently skip)."""
    results = [_result_with_output("c1", "FINAL ANSWER: e2e4")]
    call_count = {"n": 0}

    def counting_judge(case_result, case, spec=None):
        call_count["n"] += 1
        return [{"key": "specificity", "passed": True, "reason": "called"}]

    monkeypatch.setattr(run_scorecard, "_judge_if_available", counting_judge)
    run_scorecard.rescore_judge(results)
    assert call_count["n"] == 1, "judge must be called exactly once per result"


def test_rescore_judge_skips_errored_rows_like_fresh_run(monkeypatch):
    """An errored row must record a judge-skip, mirroring run_all's contract."""
    errored = _result_with_output("c-err", "", rule_scores=[])
    errored.error = "simulated timeout"
    results = [errored]

    def boom_judge(case_result, case, spec=None):
        raise AssertionError("judge must never be called on an errored row")

    monkeypatch.setattr(run_scorecard, "_judge_if_available", boom_judge)
    rescored = run_scorecard.rescore_judge(results)
    # _judge_if_available skips errored cases internally, so boom_judge isn't
    # reached — but rescore_judge delegates to it, which means the skip logic
    # in _judge_if_available handles it. Verify the judge wasn't called by the
    # fact that no AssertionError propagated.
    assert rescored[0].error == "simulated timeout"


# --- nl2sql wiring: input builder, meta, headline, --split / --tag ----------


def test_nl2sql_spec_is_registered_with_headline_and_no_judge():
    spec = run_scorecard.get_skill_spec("nl2sql")
    assert spec.skill_id == "nl2sql" and spec.golden_path.name == "nl2sql_golden.json"
    assert spec.headline_key == "executionAccuracy"
    assert spec.rubric_path is None and spec.build_input is not None


def test_run_one_sends_built_input_but_records_golden_input(monkeypatch):
    """The skill receives the rendered schema; the scorecard row keeps the
    compact golden input plus per-case meta for breakdowns."""
    sent: dict = {}

    def fake_invoke(skill_input, *, skill="", provider=None, mode="auto", **kw):
        sent.update(skill_input)
        return invoke_mod.InvocationResult(
            output="```sql\nSELECT count(*) FROM pets WHERE weight > 10\n```", provider="deepinfra", model="m"
        )

    monkeypatch.setattr(invoke_mod, "invoke", fake_invoke)
    monkeypatch.delenv("FERRY_NL2SQL_SAMPLE_ROWS", raising=False)
    case = {
        "id": "spider_dev_x",
        "input": {"question": "How many pets weigh more than 10?", "db_id": "pets_1"},
        "goldSql": "SELECT count(*) FROM pets WHERE weight  >  10",
        "hardness": "easy",
        "split": "hillclimb",
    }
    r = run_scorecard.run_one(case, provider=None, mode="subprocess", spec=run_scorecard.get_skill_spec("nl2sql"))
    assert 'CREATE TABLE "pets"' in sent["schema"]
    assert r.input == case["input"]
    assert r.meta == {"hardness": "easy", "split": "hillclimb", "db_id": "pets_1", "sampleRows": 3}
    assert run_scorecard.headline_passed(r, "executionAccuracy")


def test_judge_is_skipped_for_a_skill_without_rubric():
    spec = run_scorecard.get_skill_spec("nl2sql")
    out = run_scorecard._judge_if_available(_stub_result("c", "deepinfra"), {"id": "c"}, spec=spec)
    assert out[0]["key"] == "_judge" and "no judge rubric" in out[0]["reason"]


def test_output_paths_tag_keeps_snapshot_beside_default():
    spec = run_scorecard.get_skill_spec("nl2sql")
    md, js = run_scorecard.output_paths(spec, "baseline")
    assert md.name == "scorecard-nl2sql.baseline.md" and js.name == "scorecard-nl2sql.baseline.json"
    assert run_scorecard.output_paths(spec) == (spec.scorecard_md, spec.scorecard_json)


def test_output_paths_rejects_path_like_tags():
    with pytest.raises(ValueError):
        run_scorecard.output_paths(run_scorecard.get_skill_spec("nl2sql"), "../escape")


def test_main_rejects_unknown_split(capsys):
    assert run_scorecard.main(["--skill", "nl2sql", "--split", "nope"]) == 1
    assert "no golden cases have split 'nope'" in capsys.readouterr().err


def test_wilson_interval_bounds():
    lo, hi = run_scorecard.wilson_interval(50, 100)
    assert 0.40 < lo < 0.41 and 0.59 < hi < 0.60
    assert run_scorecard.wilson_interval(0, 10)[0] == 0.0
    assert run_scorecard.wilson_interval(10, 10)[1] == 1.0
    assert run_scorecard.wilson_interval(0, 0) == (0.0, 0.0)


def test_headline_section_counts_errored_rows_as_misses():
    spec = run_scorecard.get_skill_spec("nl2sql")

    def row(case_id, passed, hardness, error=None):
        return CaseResult(
            id=case_id, input={}, provider="deepinfra", model="m", output="",
            rule_scores=[] if error else [{"key": "executionAccuracy", "passed": passed, "reason": ""}],
            error=error, meta={"split": "hillclimb", "hardness": hardness},
        )

    results = [row("a", True, "easy"), row("b", False, "easy"), row("c", True, "hard"), row("d", False, "hard", error="timeout")]
    md = run_scorecard._render_markdown(results, use_judge=False, spec=spec)
    assert "## Headline: executionAccuracy" in md
    assert "| deepinfra | 2/4 | 50% |" in md and "| 1 |" in md  # one errored row, counted as a miss
    assert "### executionAccuracy by hardness" in md and "| deepinfra | 1/2 (50%) | 1/2 (50%) |" in md


def test_skills_without_headline_render_unchanged():
    spec = run_scorecard.get_skill_spec("chess-opening-coach")
    md = run_scorecard._render_markdown([_stub_result("c", "deepinfra")], use_judge=False, spec=spec)
    assert "Headline" not in md


def test_load_results_accepts_scorecards_written_before_meta_existed(tmp_path):
    row = asdict(_stub_result("c", "deepinfra"))
    del row["meta"]
    path = tmp_path / "old.json"
    path.write_text(json.dumps([row]))
    assert run_scorecard.load_results(path)[0].meta == {}


# --- blank replies are errors ------------------------------------------------


def _invoke_returning(monkeypatch, output, **kw):
    monkeypatch.setattr(
        invoke_mod, "invoke",
        lambda *a, **k: invoke_mod.InvocationResult(output=output, provider="zai-glm", model="m", **kw),
    )
    return {"id": "t1", "input": {"fen": "..."}, "correctAnswer": "e2e4", "answerFormat": "uci"}


def test_blank_replies_are_errors_and_pass_no_check(monkeypatch):
    for output in ("", "  \n", "<think>cut off mid-thought", "<think>done</think>\n"):
        case = _invoke_returning(monkeypatch, output, output_tokens=2048)
        r = run_scorecard.run_one(case, provider=None, mode="subprocess")
        assert r.error == "blank reply (2048 output tokens used)", repr(output)
        assert r.rule_scores == [] and r.rule_pass_rate == 0.0


def test_a_real_reply_is_not_blank(monkeypatch):
    case = _invoke_returning(monkeypatch, "<think>hm</think>\nFINAL ANSWER: e2e4")
    r = run_scorecard.run_one(case, provider=None, mode="subprocess")
    assert r.error is None and r.rule_scores


def test_transport_error_is_kept_over_blank(monkeypatch):
    case = _invoke_returning(monkeypatch, "", error="timed out")
    assert run_scorecard.run_one(case, provider=None, mode="subprocess").error == "timed out"


def test_blank_reply_never_reaches_the_judge(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("judge must never see a blank reply")

    monkeypatch.setattr(run_scorecard, "_judge_if_available", boom)
    case = _invoke_returning(monkeypatch, "")
    (fresh,) = run_scorecard.run_all([case], providers=["zai-glm"], mode="subprocess", use_judge=True)
    # A scorecard saved before this rule has error=None on its blank rows.
    (old,) = run_scorecard.rescore_judge([_result_with_output("c1", "")])
    for r in (fresh, old):
        assert r.error == "blank reply" and not any(s["passed"] for s in r.rule_scores + r.judge_scores)


def test_scorecard_shows_errors_without_breaking_the_table():
    r = _stub_result("c", "zai-glm")
    r.error = "a | b\nc"
    md = run_scorecard._render_markdown([r], use_judge=False)
    assert "| c | zai-glm | 0% | a / b c |" in md and "| zai-glm | 1 | 1 | 0% |" in md


def test_a_missing_provider_is_an_error_not_an_answer(monkeypatch):
    """ferry reports a missing key as normal reply text, with model "none"."""
    reply = invoke_mod.InvocationResult(output="No provider available for skill 'x'.", provider="gemini", model="none")
    monkeypatch.setattr(invoke_mod, "invoke", lambda *a, **k: reply)
    case = {"id": "t1", "input": {"fen": "..."}, "correctAnswer": "e2e4", "answerFormat": "uci"}
    r = run_scorecard.run_one(case, provider="gemini", mode="subprocess")
    assert r.error.startswith("No provider available") and r.rule_scores == []


# --- failing a build: --min-score and --recheck ------------------------------


_SQL_CASES = [
    {
        "id": case_id,
        "input": {"question": "How many pets are there?", "db_id": "pets_1"},
        "goldSql": "SELECT count(*) FROM pets",
        "split": "heldout",
    }
    for case_id in ("q1", "q2", "q3", "q4")
]
_RIGHT, _WRONG = "```sql\nSELECT count(*) FROM pets\n```", "```sql\nSELECT 'wrong'\n```"


def _sql_golden(tmp_path) -> str:
    path = tmp_path / "golden.json"
    path.write_text(json.dumps(_SQL_CASES))
    return str(path)


def _saved_run(tmp_path, name: str, *outputs: str) -> Path:
    """A run saved by the harness: today's verdicts on these replies."""
    spec = run_scorecard.get_skill_spec("nl2sql")
    rows = [
        CaseResult(
            id=case["id"], input=case["input"], provider="gemini", model="m", output=output,
            rule_scores=[s.as_dict() for s in spec.scorer(output, case)],
        )
        for case, output in zip(_SQL_CASES, outputs)
    ]
    path = tmp_path / name
    path.write_text(json.dumps([asdict(r) for r in rows]))
    return path


def test_a_model_that_is_always_wrong_fails_the_build(monkeypatch):
    reply = invoke_mod.InvocationResult(output="The rook wins. FINAL ANSWER: a1a1", provider="gemini", model="m")
    monkeypatch.setattr(invoke_mod, "invoke", lambda *a, **k: reply)
    monkeypatch.setattr(run_scorecard, "write_scorecard", lambda *a, **k: None)
    # Without a minimum it is a report, not a gate.
    assert run_scorecard.main(["--provider", "gemini"]) == 0
    assert run_scorecard.main(["--provider", "gemini", "--min-score", "exactMove=50"]) == 1


def test_a_score_exactly_at_the_minimum_passes(tmp_path, capsys):
    run = _saved_run(tmp_path, "run.json", _RIGHT, _RIGHT, _RIGHT, _WRONG)
    args = ["--skill", "nl2sql", "--golden", _sql_golden(tmp_path), "--recheck", str(run), "--min-score"]
    assert run_scorecard.main([*args, "executionAccuracy=75"]) == 0
    assert run_scorecard.main([*args, "executionAccuracy=76"]) == 1
    assert "executionAccuracy [gemini]: 3/4 = 75.0%, minimum 76%: TOO LOW" in capsys.readouterr().out


def test_every_provider_and_every_named_check_must_reach_its_minimum():
    spec = run_scorecard.get_skill_spec("nl2sql")

    def row(provider, case, output):
        return CaseResult(
            id=case["id"], input={}, provider=provider, model="m", output=output,
            rule_scores=[s.as_dict() for s in spec.scorer(output, case)],
        )

    good = [row("gemini", c, _RIGHT) for c in _SQL_CASES]
    bad = [row("deepinfra", c, _WRONG) for c in _SQL_CASES]
    accuracy, runs = ("executionAccuracy", 50.0), ("executes", 50.0)
    assert not run_scorecard.below_minimum(good, [accuracy, runs], _SQL_CASES, spec)
    assert run_scorecard.below_minimum(good + bad, [accuracy], _SQL_CASES, spec)
    # The wrong queries do run, so only the accuracy minimum fails.
    assert not run_scorecard.below_minimum(bad, [runs], _SQL_CASES, spec)
    assert run_scorecard.below_minimum(bad, [runs, accuracy], _SQL_CASES, spec)


def test_an_errored_question_is_a_miss_on_the_checks_it_would_have_had(capsys):
    """It has no scores, so leaving it out would let a model that times out on
    half the questions pass. Counting it on a check it never gets would be as wrong."""
    move = {"input": {}, "correctAnswer": "e2e4", "answerFormat": "uci"}
    judgment = {"input": {}, "correctAnswer": "200", "answerFormat": "centipawn-band"}
    cases = [{"id": "m1", **move}, {"id": "m2", **move}, {"id": "j1", **judgment}]
    results = [
        CaseResult(id="m1", input={}, provider="gemini", model="m", output="x",
                   rule_scores=[{"key": "exactMove", "passed": True, "reason": ""}]),
        CaseResult(id="m2", input={}, provider="gemini", model="m", output="", error="timed out"),
        CaseResult(id="j1", input={}, provider="gemini", model="m", output="", error="timed out"),
    ]
    spec = run_scorecard.get_skill_spec("chess-opening-coach")
    run_scorecard.below_minimum(results, [("exactMove", 50.0), ("evalBand", 50.0)], cases, spec)
    out = capsys.readouterr().out
    assert "exactMove [gemini]: 1/2 = 50.0%" in out and "evalBand [gemini]: 0/1 = 0.0%" in out


def test_a_misspelled_check_is_refused_before_any_model_is_called(monkeypatch, capsys):
    def boom(*a, **k):
        raise AssertionError("no model call should be paid for")

    monkeypatch.setattr(invoke_mod, "invoke", boom)
    with pytest.raises(SystemExit) as stop:
        run_scorecard.main(["--skill", "nl2sql", "--min-score", "accuracy=90"])
    assert stop.value.code == 2
    assert "use executes, executionAccuracy, readOnly" in capsys.readouterr().err


@pytest.mark.parametrize("text", ["executionAccuracy", "=90", "executionAccuracy=ninety", "executionAccuracy=101",
                                  "executionAccuracy=0.9", "executionAccuracy=1", "executionAccuracy=nan"])
def test_a_minimum_must_be_a_percentage(text, capsys):
    """0.9 meant as 90% would otherwise be read as 0.9% and let everything through."""
    with pytest.raises(SystemExit):
        run_scorecard.main(["--skill", "nl2sql", "--min-score", text])
    assert f"{text!r} is not CHECK=PERCENT" in capsys.readouterr().err


def test_recheck_confirms_saved_verdicts_and_changes_nothing(tmp_path, monkeypatch, capsys):
    run = _saved_run(tmp_path, "run.json", _RIGHT, _WRONG, _RIGHT)
    before = run.read_bytes()
    golden = _sql_golden(tmp_path)

    def boom(*a, **k):
        raise AssertionError("re-checking must not call a model or write a scorecard")

    monkeypatch.setattr(invoke_mod, "invoke", boom)
    monkeypatch.setattr(run_scorecard, "write_scorecard", boom)
    assert run_scorecard.main(["--skill", "nl2sql", "--golden", golden, "--recheck", str(run)]) == 0
    assert "run.json: 3 replies, same verdicts as saved" in capsys.readouterr().out
    assert run.read_bytes() == before


def test_recheck_flags_a_blank_reply_that_was_saved_with_scores(tmp_path, capsys):
    """Runs from before blank replies counted as errors gave them a pass on some checks."""
    run = _saved_run(tmp_path, "run.json", _RIGHT, "")
    assert run_scorecard.main(["--skill", "nl2sql", "--golden", _sql_golden(tmp_path), "--recheck", str(run)]) == 1
    assert "q2 [gemini] readOnly: pass -> not scored" in capsys.readouterr().out


def test_recheck_fails_when_a_check_no_longer_agrees_with_a_published_verdict(tmp_path, monkeypatch, capsys):
    """Loosening a check to make a case pass moves published numbers, so it can't go unnoticed."""
    run = _saved_run(tmp_path, "run.json", _RIGHT, _WRONG)
    spec = run_scorecard.get_skill_spec("nl2sql")
    strict = spec.scorer

    def loosened(output, case):
        scores = strict(output, case)
        for s in scores:
            s.passed = True
        return scores

    monkeypatch.setattr(spec, "scorer", loosened)
    args = ["--skill", "nl2sql", "--golden", _sql_golden(tmp_path), "--min-score", "executionAccuracy=50"]
    assert run_scorecard.main([*args, "--recheck", str(run)]) == 1
    out = capsys.readouterr().out
    assert "2/2 = 100.0%" in out  # today's verdicts, not the saved ones
    assert "run.json: 2 replies, 1 changed verdict(s)" in out
    assert "q2 [gemini] executionAccuracy: fail -> pass" in out


def test_recheck_says_when_a_verdict_moved_only_because_a_library_is_missing(tmp_path, monkeypatch, capsys):
    """Without python-chess one check can't run. That must not read like an edited check."""
    monkeypatch.setattr(tag_derivation, "_CHESS_AVAILABLE", False)
    spec = run_scorecard.get_skill_spec("chess-opening-coach")
    case = json.loads(spec.golden_path.read_text())[0]
    row = CaseResult(id=case["id"], input={}, provider="gemini", model="m", output="It is a good move.",
                     rule_scores=[s.as_dict() for s in spec.scorer("It is a good move.", case)])
    next(s for s in row.rule_scores if s["key"] == "reasonFaithfulness")["passed"] = True
    run = tmp_path / "run.json"
    run.write_text(json.dumps([asdict(row)]))
    assert run_scorecard.main(["--recheck", str(run)]) == 1
    assert "reasonFaithfulness: pass -> fail (skip: python-chess not installed" in capsys.readouterr().out


def test_recheck_holds_every_file_to_the_minimum(tmp_path):
    """An average would let a good run hide a bad one."""
    good = _saved_run(tmp_path, "good.json", _RIGHT, _RIGHT, _RIGHT, _RIGHT)
    bad = _saved_run(tmp_path, "bad.json", _RIGHT, _WRONG, _WRONG, _WRONG)
    args = ["--skill", "nl2sql", "--golden", _sql_golden(tmp_path), "--min-score", "executionAccuracy=50", "--recheck"]
    assert run_scorecard.main([*args, str(good)]) == 0
    assert run_scorecard.main([*args, str(bad), str(good)]) == 1


def test_recheck_never_passes_on_replies_it_could_not_check(tmp_path, capsys):
    golden = _sql_golden(tmp_path)
    empty = tmp_path / "empty.json"
    empty.write_text("[]")
    assert run_scorecard.main(["--skill", "nl2sql", "--golden", golden, "--recheck", str(empty)]) == 1
    # Replies to another skill's questions.
    run = _saved_run(tmp_path, "run.json", _RIGHT)
    assert run_scorecard.main(["--skill", "chess-opening-coach", "--recheck", str(run)]) == 1
    assert "q1: not in this test set" in capsys.readouterr().out
    # A minimum on a check that none of the saved questions get.
    spec = run_scorecard.get_skill_spec("chess-opening-coach")
    case = next(c for c in json.loads(spec.golden_path.read_text()) if c["answerFormat"] == "uci")
    row = CaseResult(id=case["id"], input={}, provider="gemini", model="m", output="FINAL ANSWER: e2e4",
                     rule_scores=[s.as_dict() for s in spec.scorer("FINAL ANSWER: e2e4", case)])
    run.write_text(json.dumps([asdict(row)]))
    assert run_scorecard.main(["--recheck", str(run)]) == 0
    assert run_scorecard.main(["--recheck", str(run), "--min-score", "evalBand=50"]) == 1
    with pytest.raises(SystemExit):
        run_scorecard.main(["--skill", "nl2sql", "--recheck", str(tmp_path / "missing.json")])


def test_the_minimum_also_applies_when_only_the_ai_grader_is_run_again(tmp_path, monkeypatch):
    run = _saved_run(tmp_path, "scorecard-nl2sql.json", _RIGHT, _WRONG)
    monkeypatch.setattr(run_scorecard, "output_paths", lambda *a: (run.with_suffix(".md"), run))
    monkeypatch.setattr(run_scorecard, "rescore_judge", lambda results, spec: results)
    monkeypatch.setattr(run_scorecard, "write_scorecard", lambda *a, **k: None)
    args = ["--skill", "nl2sql", "--golden", _sql_golden(tmp_path), "--rescore-judge", "--min-score"]
    assert run_scorecard.main([*args, "executionAccuracy=50"]) == 0
    assert run_scorecard.main([*args, "executionAccuracy=51"]) == 1
    run.write_text("[]")  # nothing was answered, so nothing reached the minimum
    assert run_scorecard.main([*args, "executionAccuracy=50"]) == 1


@pytest.mark.parametrize("extra", [["--provider", "gemini"], ["--all-providers"], ["--judge"], ["--rescore-judge"],
                                   ["--split", "heldout"], ["--tag", "x"]])
def test_recheck_refuses_options_it_would_ignore(tmp_path, extra, capsys):
    run = _saved_run(tmp_path, "run.json", _RIGHT)
    with pytest.raises(SystemExit):
        run_scorecard.main(["--skill", "nl2sql", "--recheck", str(run), *extra])
    assert "--recheck only works with" in capsys.readouterr().err


def test_a_timeout_counts_against_the_provider_that_was_asked(monkeypatch):
    """With no --provider, only a reply says which provider ferry picked. A row that
    timed out would otherwise form an "unknown" provider of its own that scores 0%."""

    def one_timeout(case, provider, mode, spec=None):
        if case["id"] == "c1":
            raise TimeoutError("too slow")
        return _stub_result(case["id"], "gemini")

    monkeypatch.setattr(run_scorecard, "run_one", one_timeout)
    results = run_scorecard.run_all([{"id": f"c{i}"} for i in range(3)], providers=[None], mode="x")
    assert [r.provider for r in results] == ["gemini"] * 3 and results[1].error
