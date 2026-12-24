# ferryman

[![CI](https://github.com/ber4444/ferryman-evals/actions/workflows/ci.yml/badge.svg)](https://github.com/ber4444/ferryman-evals/actions/workflows/ci.yml)
[![Eval harness](https://github.com/ber4444/ferryman-evals/actions/workflows/eval-harness.yml/badge.svg)](https://github.com/ber4444/ferryman-evals/actions/workflows/eval-harness.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**Tests for AI features, so you know how often the model is wrong before your
users do.**

A normal unit test expects the same output every time. An AI model words its
answer differently on each run, and can be confidently wrong. An *evaluation
harness* is a test suite built for that: it sends the model a fixed list of
questions with known answers, checks every reply, and reports how often each
model was right, how long it took and what it cost.

This repo has two parts:

- **The evaluation harness** (Python, [`eval_harness/`](eval_harness/README.md)),
  which runs the questions and scores the replies.
- **`ferry`** (Kotlin), a small command-line app and HTTP server that sends the
  same prompt to different AI providers, so they can be compared fairly.

## Find the problem, fix it, measure again

The job: turn a plain-English question into a database query. Two models answered
200 questions with known answers.

**What was wrong.** Reading the failures on the 100 practice questions showed two
fixable causes. The model couldn't see the data, so it searched for `'Math'` where
the table says `'math'`. And it repeated a few habits: extra columns, double
counting, and mistakes on "does not have" questions.

**The fix.** Show the model three example rows from each table, and add five short
rules to the [prompt](ferryman/skills/nl2sql/SKILL.md).

**The result**, on 100 other questions about databases the fix was never tuned on.
Each version ran three times, because a model's score changes from run to run:

| Model | Before | After | Change | Could it be luck? |
|---|---|---|---|---|
| Gemini 3.1 Flash-Lite | 91.7% | 94.0% | +2.3 points | Yes (p = 0.29) |
| Llama 3.3 70B | 80.7% | 83.7% | +3.0 points | Yes (p = 0.23) |

Both models scored higher, but 100 questions are too few to prove a gain this
small. On the practice questions Gemini went from 81% to 88%, which is unlikely to
be luck (p = 0.01), and Llama didn't improve at all. Quoting only that 81% to 88%
would have oversold the fix, which is why the second set of questions exists.

Running it for real also found problems that no accuracy score shows:

- **Paying for unused text.** Every question also sent descriptions of tools the
  prompt never uses: 4,209 tokens on a test question, against 391 without them.
  Turning them off halved the cost of a Gemini chess reply.
- **A server that wore out.** `ferry serve` opened new connections for every request
  and never closed them, so it began failing after a few hundred questions. Fixed.
- **Picking the model mattered more than the prompt.** Gemini beat Llama by about
  10 points before and after the fix.

<sub>Run on 2026-12-23. Every reply is in [`eval_harness/runs/`](eval_harness/runs/nl2sql),
and the [log](docs/plans/nl2sql-hillclimb.md#log) lists every version tried.</sub>

## When the model is the wrong tool

The same two models were asked 40 chess questions with published answers: find the
best move (20), and judge who is winning by picking one of five scores (20). Each
number is the average of three runs.

| Model | Best move | Who is winning | Average time | Average cost |
|---|---|---|---|---|
| Gemini 3.1 Flash-Lite | 4.7 / 20 | 5.7 / 20 | 1.6 s | $0.0006 |
| Llama 3.3 70B | 0.3 / 20 | 4.0 / 20 | 9.8 s | $0.0002 |

<sub>Run on 2026-12-23, with up to 15 questions in flight, so times are rough. Replies: [run 1](eval_harness/scorecard-chess.json),
[runs 2 and 3](eval_harness/runs/chess).</sub>

A quick demo would have hidden most of this:

- **Fluent but wrong.** In each run, 13 to 15 of Llama's 20 "best moves" were not
  even legal, and it explained them in confident prose. Picking one of the five
  scores at random would get about 4 out of 20. The lesson for an app: let a chess
  engine choose the move, and use the model only to explain it.
- **Blank replies.** In an [earlier run](eval_harness/runs/chess/2026-07-17.md), a
  third model returned nothing for 29 of 40 questions, with no error. The cause was
  on our side: its hidden "thinking" used up the reply length limit. The limit is
  now higher, a blank reply counts as an error, and the new run had none.
- **An AI grader that can't be trusted alone.** A second model graded that earlier
  run and gave passing marks for reasoning to 24 of the 29 *blank* answers. Blank
  replies no longer reach the grader, and wherever plain code can check an answer,
  it does.

## Try it without an API key

This needs only Python 3.11 or later. It tests the tests: it feeds deliberately
wrong database queries to the checker and counts how many slip through.

```bash
git clone https://github.com/ber4444/ferryman-evals && cd ferryman-evals
python3 eval_harness/nl2sql_controls.py
```

All 200 correct queries pass, and 9 of 205 subtly broken ones slip through (4%).
It also shows a known blind spot: like the public benchmark it follows, the
checker ignores a missing `DISTINCT`. Knowing how often a check is wrong tells you
how small an improvement you can believe.

## Run it against real models

You need JDK 21, Python 3.11+, Node.js (for the file-reading tool) and a key for
at least one provider.

```bash
./gradlew installDist
python3 -m venv .venv && .venv/bin/pip install -e '.[dev,chess]'

export GEMINI_API_KEY=...     # or DEEPINFRA_API_KEY

# Ask one question
build/install/ferry/bin/ferry run --skill chess-opening-coach --provider gemini \
  --input '{"fen":"3r3k/p4Qpp/8/1P2p3/1B6/P2rb1P1/1q5P/5R1K w - - 1 33","question":"Find the best move for the side to move."}'

# Score all 40 (this overwrites the committed scorecard; add --tag NAME to keep both)
.venv/bin/python eval_harness/run_scorecard.py --skill chess-opening-coach --provider gemini
```

Use `--all-providers` to compare every model listed in
[`ferryman/config.toml`](ferryman/config.toml). Any provider with an
OpenAI-compatible API, including a local [Ollama](https://ollama.com) server, can
be added there without code changes.

## What is tested

| Feature | How a reply is checked | Status |
|---|---|---|
| Chess coach | Same move or score as the published answer, plus checks for invented claims and hard-to-read prose | Run on two models |
| Plain-English question to SQL | Both queries run on the same database, and the rows must match | Run on two models, before and after a fix |
| On-device chess coach (Android) | The app saves its replies to a file, and the same checks run on that file | Scripts ready; needs a file from the [chess app](https://github.com/ber4444/compose-multiplatform-chess) |

For the on-device part, read my article [Why I Deleted Our On-Device LLM After
Writing a CI Test for It](https://proandroiddev.com/testing-an-llm-agent-like-i-test-kotlin-code-50849842ead7).

## The `ferry` app

`ferry` stores each prompt as a *skill*, a Markdown file under
[`ferryman/skills/`](ferryman/skills). It can also give a model tools, such as
reading files or fetching a web page, through the
[Model Context Protocol](https://en.wikipedia.org/wiki/Model_Context_Protocol)
(MCP), a common standard for connecting AI models to tools.

| Command | What it does |
|---|---|
| `ferry providers list` | Show the configured AI providers and whether each has a key |
| `ferry skills list` | Show the available prompts |
| `ferry tools list` | Show the tools offered by the connected MCP servers |
| `ferry run --skill <name> --input ...` | Run one prompt |
| `ferry serve --port 8080` | Serve the same thing over HTTP. Callers must send `FERRY_HTTP_TOKEN` as a bearer token |

## More

- [Evaluation harness guide](eval_harness/README.md): how checks work, a plain-language
  glossary, and how to add your own test set
- [Project status](STATUS.md): what works and what doesn't yet
- [Contributor guide](AGENTS.md)

I build and test AI features for Android and iOS apps:
[ber4444.github.io](https://ber4444.github.io).

## License

Apache-2.0, see [LICENSE](LICENSE). The test questions come from public datasets
with their own licenses: [ChessQA](eval_harness/golden/CHESS_GOLDEN_LICENSE.txt)
(MIT) and [Spider](eval_harness/golden/NL2SQL_GOLDEN_LICENSE.txt) (CC BY-SA 4.0).
