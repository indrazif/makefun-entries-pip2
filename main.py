#!/usr/bin/env python3
"""Best AI Video Formula entry: a consistent-character animation recipe, saved as UTF-8 text."""
from pathlib import Path
import os
import sys

ENTRY = """LOCK: Milo = small orange tabby, big green eyes, blue knitted scarf. Midjourney v7 sheet front/side/back --seed 4127 = REF.png
TEMPLATE: [REF.png] Milo, small orange tabby, green eyes, blue knitted scarf, [ACTION], Pixar-style 3D, soft warm light, rain, 9:16 --seed 4127 | NEG: extra cats, scarf colour change, style drift
WORKFLOW: 1 still per scene from TEMPLATE > Kling 2.1 image-to-video, 1080x1920, 24fps, 5s, motion 0.4, slow push-in, no cuts
S1: walks alone in gentle rain, unlit paper lantern, wet cobbles
S2: lantern glows warm gold, raindrops turn to sparkles, Milo looks up
S3: shares the light with 3 friends under one big umbrella
SOUND: ElevenLabs, 1 fixed voice ID for Milo's warm meow; SFX soft rain loop -18dB in all scenes; 1 gentle piano track 72 BPM, ducked -6dB under meows
CARRY: last frame of each scene = start frame of next; same seed, REF.png, one LUT; edit in CapCut, export 1080x1920 24fps"""
MAX_CHARS = 1000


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
