#!/usr/bin/env python3
"""Funniest AI Agent Joke entry: one joke about sources, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "I asked my AI agent for one source. It gave me three, and each one cites the other two."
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
