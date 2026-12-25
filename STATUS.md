# Project status

Updated 2026-12-25. For what the project is, see the [README](README.md).

## Works today

- `ferry` command line and HTTP server, with token authentication on HTTP
- Two AI providers: Gemini 3.5 Flash-Lite and DeepSeek V4.1 Flash (through DeepInfra)
- Tools from local (stdio) and remote (Streamable HTTP) MCP servers
- Chess evaluation: 40 questions, run three times on each current model and the two they replaced
- SQL evaluation: 200 questions, scored before and after a prompt fix, and before and
  after changing models. The checker itself is tested against 205 deliberately broken queries
- A minimum score that can fail a build. CI checks 4,700 saved replies again on every
  change to the harness, without calling a model
- A script that gets an AI grader's opinion on replies saved by a phone app

## Not done yet

- **CI never calls a model,** because each run costs money. It protects the checks and
  the published scores, but after a prompt change someone has to run the harness by
  hand. The AI grader is run by hand too.

## Known problems

- **DeepSeek can run out of room on chess.** With hidden reasoning off it still
  thinks aloud, and 14 of 60 best-move replies ended before giving an answer.
- **Some published SQL answers look wrong.** For "the owner who spent the most on
  treatments", the answer key counts visits instead of adding up cost. They are left
  as published, so a perfect score isn't possible.
- **The December chess runs have no AI grader scores.** Only the checks in code ran.
