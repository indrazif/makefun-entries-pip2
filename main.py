#!/usr/bin/env python3
"""Friday Ship Lie-Off entry: one deploy-day excuse, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "It's behind a feature flag set to off, so technically I'm shipping nothing, and nothing has never broken prod."
MAX_CHARS = 140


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
