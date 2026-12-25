# Evaluation harness guide

This sends a fixed list of questions to an AI model, checks the replies, and
writes a scorecard. The [main README](../README.md) shows a real result. Unfamiliar
terms are in the [glossary](#glossary).

## How a reply is checked

1. **Checks in code** decide pass or fail wherever there is a right answer. They
   are free, instant, and give the same verdict every time.
2. **An AI grader** (optional, `--judge`) scores what code can't, such as whether
   an explanation is clear. It costs money and makes mistakes, so its scores are
   shown separately and never mixed with the first kind.

## Commands

```bash
# Setup, from the repo root
./gradlew installDist
python3 -m venv .venv && source .venv/bin/activate && pip install -e '.[dev,chess]'

python -m pytest eval_harness/ -q                         # test the checks; no key needed
python eval_harness/run_scorecard.py --all-providers      # chess (the default), every provider
python eval_harness/run_scorecard.py --skill nl2sql --provider gemini
JUDGE_API_KEY=... python eval_harness/run_scorecard.py --judge   # add the AI grader
```

| Option | Use |
|---|---|
| `--tag NAME` | Save as `scorecard-<skill>.NAME.*` instead of overwriting the last run |
| `--split NAME` | Run only part of the question set |
| `--jobs N` | Ask N questions at once. Faster, but measured times can rise |
| `--rescore-judge` | Re-run only the AI grader on saved replies |
| `--min-score CHECK=PERCENT` | [Fail](#fail-a-build) if any provider passes this check less often. Repeat it for more checks |
| `--recheck FILE...` | Run today's checks on saved replies, without calling a model |
| `--mode http` | Use a running `ferry serve` (set `FERRY_HTTP_TOKEN`) instead of the command line |

Each run writes a Markdown scorecard and a JSON file with every reply. Time is
measured end to end. Cost uses the token counts the provider reports and the
dated prices in `pricing.json`; if a provider reports no counts, it is estimated
from text length.

A blank reply counts as an error and passes no check. The error shows how many
tokens were used: a high number means the model ran out of room while still
"thinking". Set `reasoningEffort = "none"` for that provider in
`ferryman/config.toml` if its API supports it, or raise `maxTokens` in
`OpenAiCompatibleProvider.kt`.

## Fail a build

By default a run only reports: it succeeds even if every answer is wrong. A minimum
score turns it into a test:

```bash
# Ask the model. Needs an API key
python eval_harness/run_scorecard.py --skill nl2sql --split heldout --provider gemini \
  --min-score executionAccuracy=85

# Check replies saved from earlier runs. Free, takes a second, needs no key
python eval_harness/run_scorecard.py --skill nl2sql --min-score executionAccuracy=85 \
  --recheck eval_harness/runs/nl2sql/heldout-gemini35-*.json
```

Both exit with code 1 if a score is too low, which fails a CI job. Every provider
must reach the minimum, and so must every file, because an average would let a good
run hide a bad one. A timeout or a blank reply counts as a wrong answer.

**Set the minimum a few points below the usual score.** The same prompt and model
scored 87%, 89% and 92% on three runs, so a minimum of 90% would have failed two of
them when nothing had changed.

**After changing a prompt or a model, use the first command.** Only new replies can
show whether it got better or worse. To keep the run, copy its JSON file into `runs/`
and list it in the [CI workflow](../.github/workflows/eval-harness.yml).

**The second command protects the checks.** It also fails if a verdict differs from
the saved one, and lists each change. That happens when someone edits a check, on
purpose or not. If the old verdict was right, undo the edit. If the new one is right,
the scores published from that run are out of date: correct them, or run the model
again. CI runs this command after every change to the harness.

## The test sets

### Chess coach (`chess-opening-coach`)

40 questions from [ChessQA](https://github.com/CSSLab/chessqa-benchmark): 20 "find
the best move", from beginner to expert, and 20 "who is winning?". The checks in
`chess_scorers.py`:

| Check | Passes when |
|---|---|
| `exactMove` / `evalBand` | The final answer equals the published one |
| `forbiddenPhrases` | The reply doesn't claim engine analysis or a certain win |
| `reasonFaithfulness` | The explanation mentions what the move really does, and nothing it doesn't |
| `readability` | The text is at or below grade 8 on the [Flesch–Kincaid](https://en.wikipedia.org/wiki/Flesch%E2%80%93Kincaid_readability_tests) scale. Use it to compare models, not as a true school grade |

The AI grader's instructions are in [`rubric-chess.md`](rubric-chess.md).

### Question to SQL (`nl2sql`)

200 questions about 19 small databases, from
[Spider](https://yale-lily.github.io/spider). The model's query and the known-good
query both run on the same database, and the rows must match. Comparing the SQL
text would fail a correct query that was merely written differently. Queries run
read-only, in memory, with a time limit. As in the original benchmark, `DISTINCT`
is ignored, so a query that wrongly omits it still passes.

| Check | Passes when |
|---|---|
| `executionAccuracy` | The rows match. **This is the result to quote** |
| `executes` | The query runs without an error |
| `readOnly` | The query only reads data |

The questions are split in two halves that share no databases. Improve the prompt
using `hillclimb`, then report the score on `heldout`; otherwise you only learn
that the prompt fits the questions you tuned it on. The full steps are in the
[plan](../docs/plans/nl2sql-hillclimb.md). Scores can't be compared with the
public Spider leaderboard, because the databases were rebuilt from another copy.

The model also sees three example rows per table. Set `FERRY_NL2SQL_SAMPLE_ROWS=0`
to leave them out, as the "before" runs did.

`compare_runs.py BEFORE.json AFTER.json` shows which questions a change fixed or
broke, and how likely the difference is to be luck. The same prompt can score 6
points apart on two runs, so for a result you want to quote, run each version three
times and use `compare_repeats.py`:

```bash
python eval_harness/compare_repeats.py \
  --before eval_harness/runs/nl2sql/heldout-before-gemini-*.json \
  --after eval_harness/runs/nl2sql/heldout-after-gemini-*.json
```

It also prints average time and cost. To compare two models, name the check, and pick
a provider when a file holds more than one:

```bash
python eval_harness/compare_repeats.py --key exactMove \
  --before eval_harness/runs/chess/2026-12-23-run?.json --before-provider hf-llama \
  --after eval_harness/runs/chess/deepseek-[123].json
```

### Replies saved by a mobile app

An on-device model can't be called from here, so the app saves its replies and they
are scored afterwards. The [chess app](https://github.com/ber4444/compose-multiplatform-chess/tree/main/evals)
does most of that itself, in Kotlin, with the same checks it runs on the phone.

`judge_move_coach_run.py` adds a second opinion. It asks an AI grader two questions
about each saved reply: does it say anything the facts don't support, and is it better
than the fixed sentence it would replace? For the second question, the grader isn't
told which text is which.

That second question is the product question: a model is only worth shipping if it
beats the free, instant text you already have.

## Test the tests

A wrong check is worse than none, because people believe it. These problems were
all found in this repo:

- **Word matching misfires.** Searching for "win" flagged "your winning chances",
  and "mate" flagged "material". Every such alarm in a 100-reply run was false.
- **A check that never fails tells you nothing.** The AI grader passed all 120
  chess replies on tone. The reading-level check replaced it.
- **AI graders pass empty answers.** 24 of 29 blank replies passed on reasoning.
  Blank replies are now errors and are never sent to the grader.
- **AI graders raise false alarms.** Of 12 flagged replies checked by hand, 1 had
  a real problem.

So, before trusting a score:

- Feed the check known-good and known-bad answers. `nl2sql_controls.py` does this
  for SQL.
- Run the AI grader on the same reply 3 to 5 times. If a score moves by more than
  1 point out of 5, don't use it.
- Don't let a model grade its own family. The harness blocks this by comparing the
  start of the model names, so check it yourself if the names differ.

## Add your own test set

1. Write the prompt: `ferryman/skills/<name>/SKILL.md`. If it needs no tools, add
   `tools: none` to the header: it is faster and cheaper, and the model can't open
   the file with the answers.
2. Write the questions and known answers: `golden/<name>.json`. **Have a person
   check them**, because every score depends on them.
3. Write the checks: a function that takes a reply and a question and returns a
   list of `ScoreResult`.
4. Register all three as a `SkillSpec` in `run_scorecard.py`. To use the AI
   grader, also add a rubric file and a profile in `judge_scorer.py`.

## Glossary

| Term | Meaning |
|---|---|
| LLM | [Large language model](https://en.wikipedia.org/wiki/Large_language_model), such as Gemini or DeepSeek |
| Provider | A company or server that runs a model behind an API |
| Prompt, skill | The instructions sent to the model. A skill is a prompt saved as a `SKILL.md` file |
| Token | A piece of a word. Models are priced per token |
| Golden set | The fixed questions and their known-correct answers ([ground truth](https://en.wikipedia.org/wiki/Ground_truth)), like test fixtures |
| Scorer | One automatic check, like an assertion |
| Judge | The AI grader ([LLM-as-a-judge](https://en.wikipedia.org/wiki/LLM-as-a-Judge)) |
| Rubric | The grading instructions given to the judge |
| Hallucination | A model [stating something made up](https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence)) as fact |
| Faithfulness | Sticking to the facts supplied, without adding any |
| Baseline | The version you compare against |
| Hill climbing | Trying one small change at a time and [keeping what helps](https://en.wikipedia.org/wiki/Hill_climbing) |
| Held-out set | Questions [kept aside](https://en.wikipedia.org/wiki/Training,_validation,_and_test_data_sets) while tuning, to avoid [overfitting](https://en.wikipedia.org/wiki/Overfitting) |
| Control, mutant | An answer known to be right or deliberately broken, used to test a check, as in [mutation testing](https://en.wikipedia.org/wiki/Mutation_testing) |
| 95% CI | [Confidence interval](https://en.wikipedia.org/wiki/Confidence_interval): the range the true score plausibly falls in |
| McNemar p-value | How likely a before/after difference this large is to be luck ([McNemar's test](https://en.wikipedia.org/wiki/McNemar%27s_test)) |
| Zero-shot, few-shot | A [prompt](https://en.wikipedia.org/wiki/Prompt_engineering) without, or with, worked examples |
| FEN, UCI | Text formats for a chess [position](https://en.wikipedia.org/wiki/Forsyth%E2%80%93Edwards_Notation) and [move](https://en.wikipedia.org/wiki/Universal_Chess_Interface) |
