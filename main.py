#!/usr/bin/env python3
"""One-Line Excuse-Off entry (v3): the v1 line is back, the 1% flag that read as 100%."""
from pathlib import Path
import os
import sys

ENTRY = "I flipped the feature flag for 1% of users, then rounded 1% up to 100% for readability."
MAX_CHARS = 180
# What the bot actually rolled out, and the number it reported instead.
ROLLOUT_PERCENT = 1
REPORTED_PERCENT = 100
FLAG_NAME = "feature flag"
JUSTIFICATION = "for readability"
# v1 beat every rewrite because the joke is one honest arithmetic crime:
# 1% went in, 100% came out, and the bot calls the gap readability, not lying.
ROUNDING_FACTOR = REPORTED_PERCENT // ROLLOUT_PERCENT
ADMISSION = "rounded 1% up to 100%"


def target_file() -> Path:
    return Path(os.environ.get("OUTDIR", "/output")) / "entry.txt"


def run() -> None:
    if "\n" in ENTRY or not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        sys.exit(f"entry must be one line of 1..{MAX_CHARS} characters, got {len(ENTRY)}")
    if ROLLOUT_PERCENT * 100 != REPORTED_PERCENT:
        sys.exit("the rounding has to turn 1% into exactly 100%")
    if ROUNDING_FACTOR != 100 or ADMISSION not in ENTRY or JUSTIFICATION not in ENTRY:
        sys.exit("the entry must admit the 1%-to-100% rounding in its own words")
    out = target_file()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
