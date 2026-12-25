# AGENTS.md

Rules for people and AI agents changing this repository. (`CLAUDE.md` just
includes this file.) The files under `ferryman/skills/` are different: they are
prompts the app sends to a model.

## What this is

- **ferryman** (command: `ferry`, repo: `ferryman-evals`): a Kotlin app that sends
  prompts to several AI providers and gives them tools over MCP.
- **`eval_harness/`**: a Python test suite that scores the replies.
- Stack: Kotlin on JDK 21, Gradle, Ktor, kotlinx.serialization, the MCP Kotlin
  SDK; Python 3.11+.

## Build and test

```bash
./gradlew build                      # compile, ktlint, detekt, Kotlin tests
./gradlew installDist                # creates build/install/ferry/bin/ferry

python3 -m venv .venv && .venv/bin/pip install -e '.[dev,chess]'   # once
.venv/bin/python -m pytest eval_harness/ -q                        # no API key needed

# After editing a check: do the saved replies still get the same verdicts?
.venv/bin/python eval_harness/run_scorecard.py --skill nl2sql --recheck eval_harness/runs/nl2sql/*.json
```

`./gradlew build` does **not** run the Python tests. Run them after changing
`eval_harness/` or any `SKILL.md`; CI runs them only when those files change.

Example inputs for each skill:

```bash
ferry run --skill hello-repo --input "summarize this repo"
ferry run --skill chess-opening-coach \
  --input '{"fen":"rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1","question":"Find the best move for the side to move."}'
ferry run --skill nl2sql \
  --input '{"question":"How many pets are there?","schema":"CREATE TABLE pets (id INTEGER, name TEXT);"}'
```

## Where things are (`src/main/kotlin/io/github/ber4444/ferryman/`)

| Package | What it does |
|---|---|
| `Main.kt` | Command line |
| `channels/` | HTTP server |
| `orchestrator/` | `Orchestrator.runSkill(name, input)`: the one entry point both use |
| `skills/` | Finds and loads `ferryman/skills/*/SKILL.md` |
| `providers/` | One interface, with Anthropic and OpenAI-compatible implementations |
| `host/` | Connects to the MCP servers in `.mcp.json` (stdio and HTTP) |
| `config/` | Reads `ferryman/config.toml` |
| `logging/` | Writes `logs/routing.jsonl` |

## Don't break

The harness depends on these:

1. Skills are found by scanning `ferryman/skills/*/SKILL.md`.
2. `ferryman/config.toml` stays valid TOML, and `ferry providers list` prints JSON.
3. `Orchestrator.runSkill(name, input)` returns a `SkillResult`.

Also:

- **Editing a `SKILL.md` body changes what is being tested.** Re-run its
  evaluation, or say plainly that the old numbers no longer apply.
- **Never invent or mock a published result.** Scorecards come from real runs.
- **Never loosen a check to make a case pass.** CI checks the saved replies again and
  fails if a verdict changed.
- **Don't build test sets that grade real companies or people.**

## Style

- Fix ktlint and detekt warnings in the code; don't relax the rules.
- Use Conventional Commits (`feat:`, `fix:`, `docs:`, ...).
- Write docs for mobile developers. Explain or link any machine-learning term;
  the glossary is in [`eval_harness/README.md`](eval_harness/README.md#glossary).

## Secrets

Keys live only in environment variables, listed in `.env.example`. Config files
name the variable, never the value.

## Adding a provider

1. Add a `[providers.<id>]` table to `ferryman/config.toml` with `type`,
   `baseUrl`, `model` and `apiKeyEnv`. For an OpenAI-compatible API, that's all.
   Optional: `reasoningEffort`, sent as `reasoning_effort`. `"none"` stops models
   that reason by default, which can otherwise return blank replies.
2. For a different API, implement it in `providers/` and add it to
   `LlmProviderFactory`.
3. Add its price to `eval_harness/pricing.json`, or its cost shows as blank.

## Cloud sandboxes

Seen in a Claude Code cloud session on 2026-10-18; check before relying on it:

- No provider keys were set, and Hugging Face and Ollama were blocked, so no
  model could be scored there.
- Google Drive, Kaggle and Zenodo were blocked too. GitHub, PyPI, npm and Maven
  Central worked.
- A fresh container has no `.venv`, so the `fetch` tool fails until you create it
  as shown above.
- To test the wiring without a key, point a `[providers.mock]` entry at a local
  fake of `POST /v1/chat/completions`. Its scores are not results.
