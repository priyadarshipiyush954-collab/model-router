---
name: route
description: Use before any task to pick the cheapest model and effort that does it well.
---
Rate the task, then delegate it with all needed context to that agent:
- light (lookup, rename, typo, short summary): `model-router:light`
- standard (feature, bug fix, tests, docs): `model-router:standard`
- heavy (architecture, security, concurrency, unclear bug, big refactor): `model-router:heavy`

Answer directly if a few sentences do. Unsure: go one tier up. If a tier fails, retry one tier up. The user's choice wins.
