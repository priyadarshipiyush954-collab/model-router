#!/usr/bin/env python3
"""Run a task on the model and effort that fit it.

  model-router "task"            guess the tier, run on the first installed CLI
  model-router - < task.txt      read the task from stdin
  model-router --install codex   add light/standard/heavy subagents to Codex
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path

# Edit these when providers rename models. (model, effort)
MODELS = {
    "claude": {"light": ("haiku", "low"), "standard": ("sonnet", "medium"), "heavy": ("opus", "max")},
    "codex": {"light": ("gpt-6-luna", "low"), "standard": ("gpt-6.2-sol", "medium"), "heavy": ("gpt-6.2-astra", "max")},
    "gemini": {"light": ("flash-lite", None), "standard": ("flash", None), "heavy": ("pro", None)},
}
DESCRIPTIONS = {
    "light": "Simple, mechanical tasks: lookups, renames, formatting, typos, short summaries.",
    "standard": "Everyday work: ordinary features, bug fixes, tests, docs.",
    "heavy": "Hard work: architecture, security, concurrency, unclear bugs, large refactors.",
}
STRONG = r"\b(architect\w*|security|vulnerab\w*|concurren\w*|race condition|deadlock|root cause|prove|threat model|migrat\w*)\b"
WEAK = r"\b(design|refactor\w*|optimi[sz]\w*|research|debug\w*|investigate|across|entire|whole)\b"
LIGHT = r"\b(typo|rename|format|spell\w*|translate|summari[sz]e|list|lookup|what is)\b"

# shortcut: English keyword score, costs zero tokens; use a small model as classifier if it misroutes often.
def classify(task):
    text = task.lower()
    score = 2 * bool(re.search(STRONG, text)) + min(len(set(re.findall(WEAK, text))), 2) + (len(text) > 1000) + (len(text) > 2500)
    if score >= 2:
        return "heavy"
    if score == 0 and len(text) < 200 and re.search(LIGHT, text):
        return "light"
    return "standard"

def command(tool, tier, task=""):
    model, effort = MODELS[tool][tier]
    if tool == "claude":
        return ["claude", "-p", "--model", model, "--effort", effort]
    if tool == "codex":
        return ["codex", "exec", "-m", model, "-c", f'model_reasoning_effort="{effort}"', "-"]
    return ["gemini", "-m", model, "-p", task]

def install_codex(force=False):
    d = Path.home() / ".codex" / "agents"
    d.mkdir(parents=True, exist_ok=True)
    for tier, (model, effort) in MODELS["codex"].items():
        f = d / f"{tier}.toml"
        if f.exists() and not force:
            print(f"skipped {f} (exists, use --force to overwrite)")
            continue
        f.write_text(
            f'name = "{tier}"\ndescription = "{DESCRIPTIONS[tier]}"\nmodel = "{model}"\n'
            f'model_reasoning_effort = "{effort}"\ndeveloper_instructions = "Do the task and report concisely."\n',
            encoding="utf-8")
        print(f"wrote {f}")

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("task", nargs="?", help='the task, or "-" for stdin')
    p.add_argument("--tool", choices=MODELS, help="default: first of claude, codex, gemini that is installed")
    p.add_argument("--tier", choices=list(DESCRIPTIONS), help="override the guess")
    p.add_argument("--dry-run", action="store_true", help="show the choice without running it")
    p.add_argument("--install", choices=["codex"], help="install the tier subagents for a tool")
    p.add_argument("--force", action="store_true", help="with --install: overwrite existing files")
    a = p.parse_args()
    if a.install:
        return install_codex(a.force)
    if not a.task:
        p.error("give a task")
    task = sys.stdin.read() if a.task == "-" else a.task
    tool = a.tool or next((t for t in MODELS if shutil.which(t)), "claude")
    tier = a.tier or classify(task)
    cmd = command(tool, tier, task)
    print(f"[router] {tool} {tier}: {' '.join(cmd[:-1] if tool == 'gemini' else cmd)}", file=sys.stderr)
    if a.dry_run:
        return 0
    exe = shutil.which(cmd[0])
    if not exe:
        sys.exit(f"{cmd[0]} is not installed or not on PATH")
    # Claude and Codex read the task from stdin, so it is never parsed as a flag or by a shell.
    stdin = None if tool == "gemini" else task
    return subprocess.run([exe, *cmd[1:]], input=stdin, text=True, encoding="utf-8").returncode

if __name__ == "__main__":
    sys.exit(main())
