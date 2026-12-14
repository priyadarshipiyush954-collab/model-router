#!/usr/bin/env python3
"""Run a task on the model and effort that fit it: router.py [--tool T] [--tier L] "task" """
import argparse, re, shutil, subprocess, sys

# Edit these when providers rename models. (model, effort)
MODELS = {
    "claude": {"light": ("haiku", "low"), "standard": ("sonnet", "medium"), "heavy": ("opus", "max")},
    "codex": {"light": ("gpt-6-luna", "low"), "standard": ("gpt-6.2-sol", "medium"), "heavy": ("gpt-6.2-astra", "max")},
    "gemini": {"light": ("flash-lite", None), "standard": ("flash", None), "heavy": ("pro", None)},
}
HEAVY = r"\b(architect\w*|design|security|vulnerab\w*|concurren\w*|race condition|deadlock|refactor\w*|migrat\w*|optimi[sz]\w*|prove|root cause|research)\b"
LIGHT = r"\b(typo|rename|format|spell\w*|translate|summari[sz]e|list|lookup|what is)\b"

# shortcut: English keyword guess, costs zero tokens; use a small model as classifier if it misroutes often.
def classify(task):
    text = task.lower()
    if re.search(HEAVY, text) or len(text) > 2000:
        return "heavy"
    if re.search(LIGHT, text) and len(text) < 200:
        return "light"
    return "standard"

def command(tool, tier):
    model, effort = MODELS[tool][tier]
    if tool == "claude":
        return ["claude", "-p", "--model", model, "--effort", effort]
    if tool == "codex":
        return ["codex", "exec", "-m", model, "-c", f'model_reasoning_effort="{effort}"', "-"]
    return ["gemini", "-m", model]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("task")
    p.add_argument("--tool", choices=MODELS, default="claude")
    p.add_argument("--tier", choices=["light", "standard", "heavy"], help="override the guess")
    p.add_argument("--dry-run", action="store_true", help="show the choice without running it")
    a = p.parse_args()
    tier = a.tier or classify(a.task)
    cmd = command(a.tool, tier)
    print(f"[router] {tier}: {' '.join(cmd)}", file=sys.stderr)
    if a.dry_run:
        return 0
    exe = shutil.which(cmd[0])
    if not exe:
        sys.exit(f"{cmd[0]} is not installed or not on PATH")
    # The task goes through stdin, so it is never parsed as a flag or by a shell.
    return subprocess.run([exe, *cmd[1:]], input=a.task, text=True, encoding="utf-8").returncode

if __name__ == "__main__":
    sys.exit(main())
