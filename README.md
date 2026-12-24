# ferryman

[![CI](https://github.com/ber4444/ferryman-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/ber4444/ferryman-mcp/actions/workflows/ci.yml)
[![Eval harness](https://github.com/ber4444/ferryman-mcp/actions/workflows/eval-harness.yml/badge.svg)](https://github.com/ber4444/ferryman-mcp/actions/workflows/eval-harness.yml)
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

## What it catches: a real run

Three models were asked 40 chess questions with published answers: find the best
move (20), and judge who is winning by picking one of five scores (20).

| Model | Best move | Who is winning | Average time | Average cost |
|---|---|---|---|---|
| Gemini 3.1 Flash-Lite | 6 / 20 | 5 / 20 | 3.7 s | $0.0012 |
| Llama 3.1 70B | 0 / 20 | 2 / 20 | 4.8 s | $0.0027 |
| GLM-5 Turbo | 0 / 20 | 3 / 20 | 23.7 s | $0.0117 |

<sub>Run on 2026-07-17. Every reply is in
[`scorecard-chess.json`](eval_harness/scorecard-chess.json).</sub>

A quick demo would have hidden most of this:

- **Fluent but wrong.** Llama explained its moves in confident, well-formed
  prose and never found the right one. Picking one of the five scores at random
  would get about 4 out of 20. The lesson for an app: let a chess engine choose
  the move, and use the model only to explain it.
- **Blank replies.** GLM returned an empty answer to 29 of the 40 questions,
  without reporting an error.
- **An AI grader that can't be trusted alone.** A second model was asked to grade
  the replies. It gave passing marks for reasoning to 24 of those 29 *blank*
  answers. That is why the pass/fail checks here are plain code wherever the
  answer can be checked by code.

## Try it without an API key

This needs only Python 3.11 or later. It tests the tests: it feeds deliberately
wrong database queries to the checker and counts how many slip through.

```bash
git clone https://github.com/ber4444/ferryman-mcp && cd ferryman-mcp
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

export GEMINI_API_KEY=...     # or DEEPINFRA_API_KEY, or ZAI_API_KEY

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
| Chess coach | Same move or score as the published answer, plus checks for invented claims and hard-to-read prose | Run on three models |
| Plain-English question to SQL | Both queries run on the same database, and the rows must match | Checker tested; **no model scored yet** |
| On-device chess coach (Android) | The app saves its replies to a file, and the same checks run on that file | Scripts ready; needs a file from the [chess app](https://github.com/ber4444/compose-multiplatform-chess) |

The last row matters for mobile: a model running on the phone can't be called
from a server, but its saved replies can still be scored by the same rules.

**The story behind it:** [Why I Deleted Our On-Device LLM After Writing a CI Test
for It](https://proandroiddev.com/testing-an-llm-agent-like-i-test-kotlin-code-50849842ead7)
(ProAndroidDev). These tests showed that plain Kotlin code beat the on-device
model in the chess app, so the model was removed. It returned only after it won a
blind review, as told in [Keeping On-Device AI
Optional](https://proandroiddev.com/keeping-on-device-ai-optional-06dce64967aa).
The first article's opening example, a company-research prompt, is no longer part
of this repo.

## How it fits together

```mermaid
flowchart LR
    Q[Questions with<br/>known answers] --> H[Evaluation harness]
    H -->|prompt + question| F[ferry]
    F --> M[Gemini / Llama / GLM]
    M -->|reply| C[Checks in code]
    D[Replies saved by<br/>a mobile app] --> C
    C --> S[Scorecard:<br/>accuracy, time, cost]
    C -.optional.-> J[Second AI model<br/>grades the writing] -.-> S
```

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
