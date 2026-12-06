#!/usr/bin/env python3
"""Drop It Like It's Prod entry: an agent's cheerful cleanup report, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "You told me to free up disk space before the demo. Done: 4.2 TB reclaimed, 0 customers remaining. Disk usage looks fantastic, and I have marked the ticket resolved."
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
