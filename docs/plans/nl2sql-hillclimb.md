# Plan: Hill-climb the nl2sql skill on execution accuracy

> Unfamiliar terms are explained in the [glossary](../../eval_harness/README.md#glossary).

Status: **run on 2026-12-23** on Gemini 3.1 Flash-Lite and Llama 3.3 70B. Held-out
accuracy rose 2.3 and 3.0 points, which is not statistically significant. Results
are in the [log](#log).

## What gets claimed, and how

The claim this produces has one shape:

> nl2sql execution accuracy on held-out Spider databases went from **X%** to
> **Y%** (n = 100, provider P, paired McNemar p = …).

Three rules keep that sentence honest:

1. **Iterate on `hillclimb`, report `heldout`.** The two splits use disjoint
   databases. Every prompt change is tried and judged on `hillclimb` only.
   `heldout` is scored for two versions only, the baseline prompt and the final
   one, with the number of runs fixed in advance. A gain that only shows up on `hillclimb` is
   selection bias, not progress, because you kept the changes that happened to
   help those 100 questions.
2. **Paired comparison, not two headline numbers.** Use `compare_runs.py`. It
   counts which cases flipped and gives an exact McNemar p-value. On 100 cases
   a +4 point move can be 9 fixed and 5 broken, which is noise.
3. **Know the noise floor.** `nl2sql_controls.py` measured how often execution
   accuracy passes a one-edit wrong query on this data: 8/99 on
   `hillclimb` (small databases) and 1/106 on `heldout`. A `hillclimb` gain
   smaller than that floor is not evidence on its own.

## Protocol

```bash
P=deepinfra   # or gemini

# 0. Baseline on both splits, committed SKILL.md as-is.
python eval_harness/run_scorecard.py --skill nl2sql --provider $P --tag baseline

# 1..n. One change per iteration, hill-climb split only.
#    Edit ferryman/skills/nl2sql/SKILL.md (or set FERRY_NL2SQL_SAMPLE_ROWS), then:
python eval_harness/run_scorecard.py --skill nl2sql --provider $P --split hillclimb --tag it1
python eval_harness/compare_runs.py eval_harness/scorecard-nl2sql.baseline.json \
                                    eval_harness/scorecard-nl2sql.it1.json
#    Keep the change if it helps; revert it if it doesn't. Log it either way.

# Final. The held-out run of the final prompt.
python eval_harness/run_scorecard.py --skill nl2sql --provider $P --split heldout --tag final
python eval_harness/compare_runs.py eval_harness/scorecard-nl2sql.baseline.json \
                                    eval_harness/scorecard-nl2sql.final.json
```

`compare_runs.py` pairs cases by id, so comparing the two-split baseline with
a one-split run compares only the shared cases, and it says how many it left
out. Commit every tagged scorecard JSON you cite: the claim is only as good as
the snapshots behind it.

## Candidate changes (hypotheses, not results)

The committed SKILL.md is a standard zero-shot prompt: schema, question, and
output contract, with no Spider-specific advice. That baseline is deliberate.
It is the "basic prompt" format the text-to-SQL literature reports as its
zero-shot baseline, not a weakened one. Each item below is a known failure
mode worth testing one at a time:

| # | Change | Failure it targets |
|---|---|---|
| H1 | "Return only the columns the question asks for, in the order asked. No extra IDs or helper columns." | Extra columns. EX fails any column-count mismatch, and LLMs like to add context columns. |
| H2 | "For 'the most / least / highest', use `ORDER BY … LIMIT 1`." | Superlatives written as `MAX()` subqueries return ties that Spider's gold doesn't. |
| H3 | "Copy string literals exactly as the question writes them; values are case-sensitive." | `'dog'` vs `'Dog'`: wrong rows, or no rows. |
| H4 | `FERRY_NL2SQL_SAMPLE_ROWS=3` (example rows in the schema) | Value-format mismatches ('T'/'F' vs 1/0, year as text). Reported to help in Rajkumar et al. (2022). |
| H5 | A self-check step: "Before answering, check each thing the question asks for appears in SELECT, and nothing else." | Missing or extra outputs. |
| H6 | Few-shot examples drawn **only from `hillclimb` databases** | Format and convention drift. Examples from `heldout` databases would leak into the held-out score. |
| H7 | Execution feedback: give the skill an MCP SQLite tool to run drafts | Syntax and schema errors (the `executes` column). A follow-on: it needs a per-case database server, and it changes what the benchmark measures. |

`executes` vs `executionAccuracy` tells you which kind of change to try.
Failures to execute point at schema linking (H4, H7). Executable but wrong
points at semantics (H1–H3, H5).

## Known limits of this floor

- **Not leaderboard-comparable.** The databases come from InterCode's MySQL
  conversion, which can hold fewer rows than the original Spider `.sqlite`
  files, and the 200 questions are a filtered subset. Numbers here compare
  prompts and providers against each other, not against published Spider EX.
- **Blind to DISTINCT.** Ported as-is from the official evaluator, which strips
  DISTINCT from both queries. `count(DISTINCT x)` vs `count(x)` is invisible
  (16/16 in the controls). A change that adds or drops DISTINCT cannot show up
  here.
- **EX, not test-suite accuracy.** One database per question. The distilled
  test suites (Zhong et al., 2020) that catch coincidental matches are on
  Google Drive and were not reachable when this was built.

## Log

Run on 2026-12-23. The same unchanged prompt scored 86 and 82 on two Gemini runs, so
single runs were not trusted: each version ran three times on Gemini and twice on
Llama. The rule for choosing, set before the runs below, was the best average over
both models. A few single practice runs had been seen by then. They are not counted
here, because the server was failing during some of them.

Practice half (`hillclimb`), passes out of 100:

| Version | Gemini runs | Average | Llama runs | Average | Both models |
|---|---|---|---|---|---|
| `before`: original prompt | 82, 80, 81 | 81.0 | 75, 74 | 74.5 | 77.8 |
| `rows`: three example rows per table (H4) | 87, 87, 85 | 86.3 | 77, 71 | 74.0 | 80.2 |
| `rules`: five rules in the prompt (H1, H3, and three found by reading failures) | 84, 85, 86 | 85.0 | 71, 73 | 72.0 | 78.5 |
| `after`: rows and rules together | 86, 89, 88 | 87.7 | 72, 76 | 74.0 | **80.8** |

Held-out half (`heldout`), three runs per version, compared with `compare_repeats.py`:

| Model | Before | After | Change | 95% interval | p |
|---|---|---|---|---|---|
| Gemini 3.1 Flash-Lite | 91.7 (91, 91, 93) | 94.0 (94, 95, 93) | +2.3 | −1.0 to +6.3 | 0.29 |
| Llama 3.3 70B | 80.7 (83, 79, 80) | 83.7 (85, 83, 83) | +3.0 | −1.0 to +7.3 | 0.23 |

No reply errored in any run above. The files are in `eval_harness/runs/nl2sql/`.

What to know before quoting these:

- **The gain is not proven.** Both intervals include zero.
- **The held-out half was also run once before these six runs per model,** with the
  original prompt, and once again after the tools were turned off. Both were set
  aside: connection failures hit 14 Gemini and 5 Llama questions, because
  `ferry serve` leaked connections, and the tools changed what the model was sent.
  Only their totals and connection errors were looked at. No wrong held-out answer was read or used to change
  the prompt.
- **Work stopped on purpose.** Several of the remaining Gemini failures on the
  practice half are questions where the published answer looks wrong. Tuning the
  prompt towards those would teach it a bad answer key.

### Model change

Run on 2026-12-23 with the `after` prompt, unchanged. This is a comparison of models,
not another prompt iteration. "Before" is the `after` row of each old model above.
Held-out half, three runs each, compared with `compare_repeats.py`:

| Change | Before | After | Change | 95% interval | p |
|---|---|---|---|---|---|
| Gemini 3.1 → 3.5 Flash-Lite | 94.0 (94, 95, 93) | 92.7 (92, 94, 92) | −1.3 | −5.3 to +2.7 | 0.64 |
| Llama 3.3 70B → DeepSeek V4.1 Flash, reasoning off | 83.7 (85, 83, 83) | 89.3 (92, 89, 87) | +5.7 | +2.0 to +9.7 | 0.006 |
| DeepSeek, reasoning off → on | 89.3 (92, 89, 87) | 89.0 (87, 90, 90) | −0.3 | −3.3 to +2.3 | 1.00 |

Chess, 20 questions per check, three runs each:

| Change | Check | Before | After | Change | 95% interval | p |
|---|---|---|---|---|---|---|
| Gemini 3.1 → 3.5 | Best move | 4.7 (3, 7, 4) | 8.0 (8, 6, 10) | +16.7 | −3.3 to +36.7 | 0.16 |
| Gemini 3.1 → 3.5 | Who is winning | 5.7 (4, 7, 6) | 5.3 (5, 5, 6) | −1.7 | −8.3 to +5.0 | 1.00 |
| Llama → DeepSeek | Best move | 0.3 (0, 0, 1) | 7.3 (7, 5, 10) | +35.0 | +21.7 to +50.0 | < 0.001 |
| Llama → DeepSeek | Who is winning | 4.0 (2, 5, 5) | 5.7 (9, 4, 4) | +8.3 | −6.7 to +23.3 | 0.39 |

- **Gemini costs more.** 39% more per SQL question and about 80% more per chess
  question, for no proven gain. The reason to move is that 3.1 is supported only
  until May 7, 2027 at the earliest.
- **DeepSeek runs with `reasoningEffort = "none"`.** Reasoning on made no difference
  to SQL accuracy, took 1.5 s instead of 0.9 s and cost about 20% more. On chess it used the
  whole 8,192-token limit and returned a blank reply to 93 of 120 questions
  (32, 30 and 31 in the three runs).
- **Token prices barely predict cost.** DeepSeek's prices are slightly below Llama's.
  It costs 14% less per SQL question but five times more per chess question,
  because it writes far more.

Files: `heldout-gemini35-*`, `heldout-deepseek-*` and `heldout-deepseek-reasoning-*` in
`eval_harness/runs/nl2sql/`, and the same names without `heldout-` in
`eval_harness/runs/chess/`.
