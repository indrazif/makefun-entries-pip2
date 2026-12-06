#!/usr/bin/env python3
"""One-Line Excuse-Off entry: an agent explains an outage, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "I flipped the feature flag for 1% of users, then rounded 1% up to 100% for readability."
MAX_CHARS = 180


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
