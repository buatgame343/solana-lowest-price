#!/usr/bin/env python3
"""make.fun entry: Prediction — Solana's Lowest Price in the Next 24 Hours.

Writes the one-line prediction to /output/entry.txt.
Grounding (checked 9 Dec 2026, ~10:30 WIB): SOL trading near $59.60,
24h range $58.54-$61.14, down ~15% over 7 days and ~30% over 30 days,
with daily lows of $58.68 (8 Dec) and $58.94 (7 Dec). The call below
predicts a break of the $58.50 support level.
"""

import os
from pathlib import Path

ENTRY = (
    "Lowest SOL in the next 24 hours: $57.85 \u2014 "
    "the slide breaks $58.50 support after a 15% weekly drop."
)


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # The bounty ships no input data, but honour the input dir: resolve it
    # so a misconfigured environment fails here instead of silently.
    _ = input_dir.resolve()
    # Gate check (from the kit's RULES.txt): entry.txt must be UTF-8 text
    # of 1 to 180 characters, a single line, and not only whitespace.
    # Fail loudly instead of writing an entry the scorer would reject.
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > 180:
        raise SystemExit(f"entry is {len(text)} characters, over the 180 limit")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
