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

## Limits

- Chat apps and other tools are not covered: a skill cannot change the model there.
- Model names change. Edit `MODELS` in `router.py` and the files in `agents/`.
- Your plan must include the models. `max` effort uses many tokens.

## License

MIT

## Support

If model-router helps you, please **star the repo** ⭐ so others can find it.
