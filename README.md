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

## Three product decisions made by testing

| Question | What the test showed | Decision |
|---|---|---|
| **Is a phone's built-in AI good enough to ship?** It explains moves in my [chess app](https://github.com/ber4444/compose-multiplatform-chess) | Apple's model made 8 false claims in 100 answers the app would have shown. After a fix it made none, and a blind review preferred it to the app's own text 53 to 2, with 45 ties. Gemini Nano needed a fix too ([results](https://github.com/ber4444/compose-multiplatform-chess/blob/main/evals/scorecard.md#blind-reviews)) | Both held back, fixed, then shipped |
| **Which engine should write live captions?** For my [video app](https://github.com/ber4444/kmp-videos) | Soniox v6 got 19.9% of words wrong, Deepgram Nova-3 got 27.6%. Deepgram was faster: 1.4 s against 6.1 s ([results](https://github.com/ber4444/kmp-videos/tree/main/eval)) | Soniox v6 |
| **Should a newer, pricier Gemini replace the old one?** For the database questions below | 92.7% right against 94.0%, a gap that could be luck, at 39% more per question ([results](#your-ai-model-is-being-retired-is-the-replacement-any-good)) | Yes, because Google guarantees the old one only until May 2027 |

The first two were tested in those apps' own repos, the third with the harness here.

**What these tests don't prove.** Apple's model ran in the iPhone simulator, not on a
phone, and both phone models were tested on opening moves only. The blind reviewer was
another AI model, and no person checked its verdicts. The captions test used 21
one-minute clips from one organization.

## What's in this repo

- **The evaluation harness** (Python, [`eval_harness/`](eval_harness/README.md)),
  which runs the questions and scores the replies.
- **`ferry`** (Kotlin), a small command-line app and HTTP server that sends the
  same prompt to different AI providers, so they can be compared fairly.

## Stop a worse model from shipping

A report protects nobody unless a bad score can fail the build. Give the harness a
minimum, and it does. Here the old Llama model misses an 85% minimum, and the DeepSeek
model that replaced it passes:

```console
$ python3 eval_harness/run_scorecard.py --skill nl2sql --min-score executionAccuracy=85 \
    --recheck eval_harness/runs/nl2sql/heldout-after-llama-2.json \
              eval_harness/runs/nl2sql/heldout-deepseek-2.json

heldout-after-llama-2.json: 100 replies, same verdicts as saved
  executionAccuracy [hf-llama]: 83/100 = 83.0%, minimum 85%: TOO LOW
heldout-deepseek-2.json: 100 replies, same verdicts as saved
  executionAccuracy [deepinfra]: 89/100 = 89.0%, minimum 85%: ok

$ echo $?
1
```

`--recheck` scores replies saved from real runs (here, each model's middle run of
three), so it is free and needs no API key. Leave it out, and the harness asks the
model instead.

[CI](.github/workflows/eval-harness.yml) checks 4,700 saved replies again on every
change to the harness. It fails if a current model is below 85%, or if any verdict
differs from the saved one, so loosening a check can't quietly raise a score. It can't
judge a new prompt, because that takes new replies
([guide](eval_harness/README.md#fail-a-build)).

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
| Gemini 3.1 Flash-Lite | 91.7% | 94.0% | +2.3 points | Yes |
| Llama 3.3 70B | 80.7% | 83.7% | +3.0 points | Yes |

Both models scored higher, but 100 questions are too few to prove a gain this
small. On the practice questions Gemini went from 81% to 88%, which is unlikely to
be luck, and Llama didn't improve at all. Quoting only that 81% to 88% would have
oversold the fix, which is why the second set of questions exists.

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

## Your AI model is being retired. Is the replacement any good?

AI companies retire old models, so sooner or later an app has to switch. The new one
can be better, worse or just pricier, and the way to find out is to ask both the same
questions. Here the job is turning a plain-English question into a database query.
Each model answered 100 questions with known answers, three times, with the same prompt:

| Change | Before | After | Could it be luck? | Average time | Average cost |
|---|---|---|---|---|---|
| Gemini 3.1 → 3.5 Flash-Lite | 94.0% | 92.7% | Yes | 1.0 s → 0.9 s | $0.00046 → $0.00064 |
| Llama 3.3 70B → DeepSeek V4.1 Flash | 83.7% | 89.3% | Unlikely | 6.8 s → 0.9 s | $0.00017 → $0.00014 |

DeepSeek is a clear improvement on Llama here. The newer Gemini is not measurably
better or worse, and costs 39% more per question. It replaces 3.1 because Google
guarantees that one only until May 2027.

<sub>Run on 2026-12-23. [Details](docs/plans/nl2sql-hillclimb.md#model-change).</sub>

## Where AI is the wrong tool

Some jobs shouldn't go to an AI model at all, however well it writes. Four models,
the two in use now and the two they replaced, got 40 chess questions with published
answers: find the best move (20), and judge who is winning by picking one of five
scores (20).
Each number is the average of three runs.

| Model | Best move | Who is winning | Average time | Average cost |
|---|---|---|---|---|
| Gemini 3.1 Flash-Lite (old) | 4.7 / 20 | 5.7 / 20 | 1.6 s | $0.0006 |
| Gemini 3.5 Flash-Lite | 8.0 / 20 | 5.3 / 20 | 1.8 s | $0.0011 |
| Llama 3.3 70B (old) | 0.3 / 20 | 4.0 / 20 | 9.8 s | $0.0002 |
| DeepSeek V4.1 Flash | 7.3 / 20 | 5.7 / 20 | 21.4 s | $0.0008 |

<sub>Run on 2026-12-23, with up to 15 questions in flight per model, so times are
rough. Every reply is in [`eval_harness/runs/chess`](eval_harness/runs/chess).</sub>

A quick demo would have hidden most of this:

- **Fluent but wrong.** The best model still misses 12 of 20 best moves, and 5 to 7
  of its answers in each run were not even legal. Picking one of the five scores at
  random would get about 4 out of 20. The lesson for an app: let a chess engine
  choose the move, and use the model only to explain it.
- **Thinking until it runs out of room.** DeepSeek reasons before it answers unless
  told not to. Left on, that returned a blank reply to 93 of 120 chess questions, so
  it is turned off in the [config](ferryman/config.toml). Even then, 14 of its 60
  best-move replies hit the length limit while still working the problem out.
- **Blank replies.** In an [earlier run](eval_harness/runs/chess/2026-07-17.md), a
  third model returned nothing for 29 of 40 questions, with no error. The cause was
  on our side: its hidden "thinking" used up the reply length limit. The limit is
  now higher and a blank reply counts as an error, which is how the DeepSeek problem
  above was caught.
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

# Score all 40 (writes eval_harness/scorecard-chess.md; add --tag NAME to keep several)
.venv/bin/python eval_harness/run_scorecard.py --skill chess-opening-coach --provider gemini
```

Use `--all-providers` to compare every model listed in
[`ferryman/config.toml`](ferryman/config.toml). Any provider with an
OpenAI-compatible API, including a local [Ollama](https://ollama.com) server, can
be added there without code changes.

## What is tested

| Feature | How a reply is checked | Status |
|---|---|---|
| Chess coach | Same move or score as the published answer, plus checks for invented claims and hard-to-read prose | Run on four models |
| Plain-English question to SQL | Both queries run on the same database, and the rows must match | Run on four models, and before and after a prompt fix |
| On-device chess coach (iPhone and Android) | Code in the app rejects bad answers, and a blind review compares the rest with the app's own text | Run on Apple's model and Gemini Nano, in the [chess app's repo](https://github.com/ber4444/compose-multiplatform-chess/tree/main/evals) |

Testing also removed models. The phone models first lost to the app's own text, as I
describe in [Why I Deleted Our On-Device LLM After Writing a CI Test for
It](https://proandroiddev.com/testing-an-llm-agent-like-i-test-kotlin-code-50849842ead7).
They came back only after winning a blind review:
[Keeping On-Device AI Optional](https://proandroiddev.com/keeping-on-device-ai-optional-06dce64967aa).
A small Qwen3 model in the desktop app contradicted the facts in at least 31 of the 81
answers it would have shown, so I
[removed it too](https://github.com/ber4444/compose-multiplatform-chess/blob/main/docs/benchmarks/on-device-ai/desktop-qwen3-coach-2026-11.md).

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
