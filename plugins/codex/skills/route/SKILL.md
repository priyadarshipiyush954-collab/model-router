---
name: route
description: Use before any task to pick the cheapest model and reasoning effort that does it well.
---
Rate the task, then spawn a subagent with that name and all needed context:
- `light`: lookup, rename, typo, short summary
- `standard`: feature, bug fix, tests, docs
- `heavy`: architecture, security, concurrency, unclear bug, big refactor

Answer directly if a few sentences do. Unsure: go one tier up. If a tier fails, retry one tier up. The user's choice wins.
If these subagents do not exist, tell the user to run `model-router --install codex` once.
