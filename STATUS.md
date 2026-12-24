# Project status

Updated 2026-12-23. For what the project is, see the [README](README.md).

## Works today

- `ferry` command line and HTTP server, with token authentication on HTTP
- Three AI providers: Gemini, Llama (through DeepInfra) and GLM (through z.ai)
- Tools from local (stdio) and remote (Streamable HTTP) MCP servers
- Chess evaluation: 40 questions, run on all three providers on 2026-07-17
- SQL evaluation: 200 questions, with the checker itself tested against 205
  deliberately broken queries
- Scripts that score replies saved by an Android app

## Not done yet

- **No model has been scored on the SQL questions.** The steps are in the
  [plan](docs/plans/nl2sql-hillclimb.md).
- **The chess questions come from a public dataset.** Building a set from real
  games, checked with a chess engine, is
  [planned](docs/plans/chess-lichess-curation.md).
- **The AI grader runs by hand, not in CI,** because each run costs money.

## Known problems

- **Blank replies are not treated as errors.** 29 of 40 GLM replies in the chess
  run were empty. They correctly fail the right-answer checks, but the AI grader
  passed most of them, and they pass the forbidden-phrase check. Ignore the GLM
  grader scores and the blended "mean pass rate" in that scorecard.
- **The chess scorecard is older than some checks.** It was made before the
  reading-level check and later fixes to the invented-claims check. The
  right-move and right-score results are not affected.
- **Ktor, kotlinx.serialization and Kotlin need security updates:**
  [ferryman-mcp#20](https://github.com/ber4444/ferryman-mcp/issues/20).
