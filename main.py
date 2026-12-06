#!/usr/bin/env python3
"""Last $100 entry: how the final hundred gets spent, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "$58 on groceries, $30 on gas to get to work Monday, and $12 on a birthday cake with my daughter's name on it, because in ten years she won't remember we were broke, but she'll remember the cake."
MAX_CHARS = 280


def target_file() -> Path:
    return Path(os.environ.get("OUTDIR", "/output")) / "entry.txt"


def run() -> None:
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        sys.exit(f"entry must be 1..{MAX_CHARS} characters, got {len(ENTRY)}")
    out = target_file()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
