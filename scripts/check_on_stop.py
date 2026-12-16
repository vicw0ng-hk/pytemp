"""Adapt the mise check task to the Codex and Claude Code Stop hook protocol."""

import json
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MAX_OUTPUT = 4_000


def run_checks(cwd: Path, *, stop_hook_active: bool) -> dict[str, str]:
    """Block the first failure and report any persistent failure without looping."""
    try:
        result = subprocess.run(
            ["mise", "run", "check"],
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            check=False,
        )
    except OSError as exc:
        message = f"Could not run `mise run check`: {exc}"
    else:
        if result.returncode == 0:
            return {}
        message = f"`mise run check` failed (exit {result.returncode})."
        output = result.stdout.strip()
        if output:
            excerpt = output[-MAX_OUTPUT:]
            if len(output) > MAX_OUTPUT:
                excerpt = f"[earlier output omitted]\n{excerpt}"
            message = f"{message}\n\n{excerpt}"

    if stop_hook_active:
        return {
            "systemMessage": f"Project checks still failing after the Stop hook retry. {message}"
        }
    return {"decision": "block", "reason": message}


def main() -> None:
    payload = json.load(sys.stdin)
    cwd = Path(payload.get("cwd") or PROJECT_ROOT)
    response = run_checks(cwd, stop_hook_active=payload.get("stop_hook_active") is True)
    if response:
        print(json.dumps(response))


if __name__ == "__main__":
    main()
