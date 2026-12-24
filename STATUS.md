# Project status

Updated 2026-12-23. For what the project is, see the [README](README.md).

## Works today

- `ferry` command line and HTTP server, with token authentication on HTTP
- Two AI providers: Gemini 3.5 Flash-Lite and DeepSeek V4.1 Flash (through DeepInfra)
- Tools from local (stdio) and remote (Streamable HTTP) MCP servers
- Chess evaluation: 40 questions, run three times on each current model and the two they replaced
- SQL evaluation: 200 questions, scored before and after a prompt fix, and before and
  after changing models. The checker itself is tested against 205 deliberately broken queries
- Scripts that score replies saved by an Android app

## Not done yet

- **The SQL prompt gain isn't proven.** Both models used then scored 2 to 3 points higher on the
  held-out questions, which 100 questions can't tell apart from luck. Proving a
  gain that small needs more held-out questions, from databases not used yet.
- **The chess questions come from a public dataset.** Building a set from real
  games, checked with a chess engine, is
  [planned](docs/plans/chess-lichess-curation.md).
- **The AI grader runs by hand, not in CI,** because each run costs money.

## Known problems

- **DeepSeek can run out of room on chess.** With hidden reasoning off it still
  thinks aloud, and 14 of 60 best-move replies ended before giving an answer.
- **Some published SQL answers look wrong.** For "the owner who spent the most on
  treatments", the answer key counts visits instead of adding up cost. They are left
  as published, so a perfect score isn't possible.
- **The December chess runs have no AI grader scores.** Only the checks in code ran.
