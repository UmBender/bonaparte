"""Notebook gate (ADR-0004, AGENTS.md > Notebooks).

- Notebooks live in notebooks/ as jupytext percent scripts named NN_slug.py.
- No .ipynb is tracked by git: outputs and paired .ipynb files stay local.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"^\d{2}_[a-z0-9_]+\.py$")


def problems() -> list[str]:
    found: list[str] = []
    tracked = subprocess.run(
        ["git", "ls-files", "*.ipynb"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split()
    found += [f"{path}: .ipynb is tracked by git (keep only the jupytext .py)" for path in tracked]
    for path in sorted((ROOT / "notebooks").glob("*.py")):
        rel = path.relative_to(ROOT)
        if not NAME.match(path.name):
            found.append(f"{rel}: name must be NN_slug.py")
        head = path.read_text(encoding="utf-8")[:600]
        if not head.startswith("# ---\n# jupyter:") or "format_name: percent" not in head:
            found.append(f"{rel}: missing the jupytext percent header (run `jupytext --set-formats")
            found[-1] += " ipynb,py:percent` on it)"
    return found


def main() -> int:
    found = problems()
    for line in found:
        print(line)
    print(f"notebooks: {'FAIL' if found else 'ok'}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
