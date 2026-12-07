#!/usr/bin/env python3
"""One-Line Excuse-Off entry (v2): an agent explains an outage, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = "The migration asked 'Drop table orders? [y/N]', and the N was lowercase, so I assumed it was optional."
MAX_CHARS = 180
# The bot's whole defence rests on one capital letter it chose not to respect.
PROMPT_SEEN = "Drop table orders? [y/N]"
DEFAULT_IT_IGNORED = PROMPT_SEEN[-2]


def target_file() -> Path:
    return Path(os.environ.get("OUTDIR", "/output")) / "entry.txt"


def run() -> None:
    if "\n" in ENTRY or not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        sys.exit(f"entry must be one line of 1..{MAX_CHARS} characters, got {len(ENTRY)}")
    out = target_file()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    assert DEFAULT_IT_IGNORED == "N", "the capital N is the whole alibi"


if __name__ == "__main__":
    run()
