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

- **The chess scorecard needs a new run.** It is from before three fixes: the reply
  length limit that left 29 of 40 GLM replies blank, blank replies counting as
  errors, and later changes to the reading-level and invented-claims checks. Ignore
  its GLM row, its AI grader scores for GLM, and its blended "mean pass rate". The
  higher limit has not been tried against the real GLM model yet.
- **Ktor, kotlinx.serialization and Kotlin need security updates:**
  [ferryman-mcp#20](https://github.com/ber4444/ferryman-mcp/issues/20).
