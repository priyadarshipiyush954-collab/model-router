# model-router

Cheap model for small jobs, top model at maximum effort for hard ones. One install per AI tool.

| Tier | Claude Code | Codex CLI | Gemini CLI |
|------|-------------|-----------|------------|
| light (typo, rename, lookup) | haiku, low | gpt-6-luna, low | flash-lite |
| standard (feature, bug fix, tests) | sonnet, medium | gpt-6.2-sol, medium | flash |
| heavy (architecture, security, hard bugs) | opus, max | gpt-6.2-astra, max | pro |

## Install

### Claude Code

    /plugin marketplace add priyadarshipiyush954-collab/model-router
    /plugin install model-router@piyush-model-router

Restart the session. Claude hands each task to the `light`, `standard` or `heavy` agent.
Your main chat model stays the same, so run `/model sonnet` to save tokens.

### Codex CLI

    codex plugin marketplace add priyadarshipiyush954-collab/model-router

Then open `/plugins` inside Codex and install **model-router**. It adds the routing skill.
Install the three subagents it uses, once:

    pipx install git+https://github.com/priyadarshipiyush954-collab/model-router.git
    model-router --install codex

Codex only starts subagents when asked, so begin with "use model-router".

### Gemini CLI

    gemini extensions install https://github.com/priyadarshipiyush954-collab/model-router

Restart Gemini CLI. The extension adds `light`, `standard` and `heavy` subagents and tells Gemini to use them.

### Any CLI, from the terminal

    pipx install git+https://github.com/priyadarshipiyush954-collab/model-router.git

    model-router "fix the typo in README"
    model-router --tool codex "find the root cause of this deadlock"
    model-router --tier heavy "review this design"
    model-router --dry-run "add a logout button"
    git diff | model-router -

It picks the model before the run, so the switch always happens. Without `--tool` it uses the
first of Claude, Codex, Gemini that is installed. It guesses the tier from English keywords
and costs no tokens; use `--tier` when it guesses wrong. Without pipx, run `python router.py` from a clone.

### ChatGPT, Claude app, Gemini app, Cursor, Copilot and others

These apps cannot be switched by a plugin. Paste the prompt below and the AI will tell you
which model to pick, and you switch it yourself.

| Where | Paste it in |
|---|---|
| Claude app or website | Settings, personal instructions |
| ChatGPT | Settings → Personalization → Custom instructions |
| Gemini app or website | Settings, instructions for Gemini |
| Cursor | Settings → Rules → User Rules |
| GitHub Copilot | `.github/copilot-instructions.md` in your project |
| Tools that read `AGENTS.md` | `AGENTS.md` in your project |
| Any other chat | Your first message |

```text
Before each task, rate it:
- light (typo, rename, lookup, short summary): smallest, fastest model, low effort
- standard (feature, bug fix, tests, docs): mid-size model, medium effort
- heavy (architecture, security, concurrency, unclear bug, large refactor): most capable model, maximum effort
Start your reply with "Tier: <tier>". If the current model or effort does not fit, say which to
switch to. You cannot switch it yourself, so never claim you did. If unsure, choose the higher tier.
```

Menu names change with app updates.

## How it saves tokens

- The plugin adds about 140 tokens to a session. The routing skill is about 100 tokens when used.
- Light and standard agents have turn limits, so a stuck cheap task stops early.
- If a few sentences answer the task, the AI answers directly instead of delegating.

## Limits

- Routing inside Claude Code, Codex and Gemini is an instruction the model follows. Only the terminal command guarantees the switch.
- Model names change. Edit `MODELS` in `router.py`, and the files in `plugins/claude/agents/` and `agents/`.
- Your plan must include the models. `max` effort uses many tokens.

## Update

    /plugin marketplace update piyush-model-router        # Claude Code
    gemini extensions update model-router                 # Gemini CLI
    pipx upgrade model-router                             # terminal command

## Contributing

Model names change often. A pull request that updates them is welcome.

## License

MIT

## Support

If model-router helps you, please **star the repo** ⭐ so others can find it.
