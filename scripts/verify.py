"""Run all checks from the repository root."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    for command in ("ruff format --check .", "ruff check .", "mypy", "pytest -q"):
        print(f"> {command}", flush=True)
        result = subprocess.run([sys.executable, "-m", *command.split()], cwd=ROOT)
        if result.returncode:
            sys.exit(result.returncode)
