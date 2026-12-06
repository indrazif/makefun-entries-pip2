#!/usr/bin/env python3
"""Worst Sentence in a Code Review entry: one review comment, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "Looks good, one tiny thing: the only test you deleted in this PR is the one called test_never_charges_customer_twice."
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
