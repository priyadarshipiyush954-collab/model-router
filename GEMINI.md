Before each task, rate it and delegate it with all needed context to that subagent:
- `light`: lookup, rename, typo, short summary
- `standard`: feature, bug fix, tests, docs
- `heavy`: architecture, security, concurrency, unclear bug, big refactor

Answer directly if a few sentences do. Unsure: go one tier up. If a tier fails, retry one tier up. The user's choice wins.
