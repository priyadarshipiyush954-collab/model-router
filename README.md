# model-router

Cheap model for small jobs, top model at maximum effort for hard ones.

| Tier | Claude | Codex | Gemini |
|------|--------|-------|--------|
| light | haiku, low | gpt-6-luna, low | flash-lite |
| standard | sonnet, medium | gpt-6.2-sol, medium | flash |
| heavy | opus, max | gpt-6.2-astra, max | pro |

## Claude Code plugin

Inside Claude Code, run:

    /plugin marketplace add priyadarshipiyush954-collab/model-router
    /plugin install model-router@piyush-model-router

Restart the session. Claude then delegates tasks to the `light`, `standard` or `heavy` agent.
The main chat model does not change, so set it to Sonnet (`/model sonnet`) to save tokens.
Routing is an instruction the model follows, not a guarantee.

## Script for Claude Code, Codex CLI and Gemini CLI

Needs Python 3 and the tool you pick, already signed in.

    git clone https://github.com/priyadarshipiyush954-collab/model-router.git
    cd model-router

    python router.py "fix the typo in README"
    python router.py --tool codex "find the root cause of this deadlock"
    python router.py --tool gemini --tier heavy "review this design"
    python router.py --dry-run "add a logout button"

The script picks the model before the run, so switching is guaranteed. It guesses the tier from
English keywords; use `--tier` when it guesses wrong.

## Add it to every AI

Only the plugin and the script change the model. Everywhere else, the AI can only
**recommend** a model and you switch it yourself.

| Where you work | What to do | Switches the model? |
|---|---|---|
| Claude Code | Install the plugin (above) | Yes, by delegating to an agent |
| Codex CLI | `python router.py --tool codex "task"` | Yes |
| Gemini CLI | `python router.py --tool gemini "task"` | Yes (no effort setting) |
| Claude app or website | Paste the prompt below into your personal instructions in Settings | No |
| ChatGPT | Settings → Personalization → Custom instructions | No |
| Gemini app or website | Add it to your instructions for Gemini in Settings | No |
| Cursor | Settings → Rules → User Rules | No |
| GitHub Copilot | Save it in `.github/copilot-instructions.md` in your project | No |
| Other coding tools that read `AGENTS.md` | Save it in `AGENTS.md` in your project | No |
| Any other AI chat | Send it as your first message | No |

Menu names can change with app updates.

### Prompt to paste

```text
Before each task, rate it:
- light (typo, rename, lookup, short summary): smallest, fastest model, low effort
- standard (feature, bug fix, tests, docs): mid-size model, medium effort
- heavy (architecture, security, concurrency, unclear bug, large refactor): most capable model, maximum effort
Start your reply with "Tier: <tier>". If the current model or effort does not fit, say which to
switch to. You cannot switch it yourself, so never claim you did. If unsure, choose the higher tier.
```

## Limits

- Chat apps cannot be switched automatically.
- Model names change. Edit `MODELS` in `router.py` and the files in `agents/`.
- Your plan must include the models. `max` effort uses many tokens.

## License

MIT

## Support

If model-router helps you, please **star the repo** ⭐ so others can find it.
