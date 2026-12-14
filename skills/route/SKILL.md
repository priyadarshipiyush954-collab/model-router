---
name: route
description: Use before starting any task, to pick the cheapest model and effort that can do it well.
---
Pick one tier for the task:

| Tier | Examples | Agent |
|------|----------|-------|
| light | lookup, rename, formatting, typo, short summary | `model-router:light` |
| standard | ordinary feature, bug fix, tests, docs | `model-router:standard` |
| heavy | architecture, security, concurrency, unclear bug, large refactor | `model-router:heavy` |

- Delegate the task to that agent, passing all the context it needs.
- If you can answer in a few sentences without tools, just answer. Delegating would cost more.
- Unsure between two tiers: take the higher one.
- If light or standard fails, retry once one tier up.
- If the user names a model or tier, obey.

If your tool cannot run subagents, you cannot switch models yourself. Tell the user which tier and effort to select.
