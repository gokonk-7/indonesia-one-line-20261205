#!/usr/bin/env python3
"""Indonesia in One Line -- make.fun entry (program/v1).

Writes a single line promoting Indonesia to /output/entry.txt.
Deterministic, stdlib only, no network: two runs produce byte-identical
output. See VARIANTS.md for the candidate lines and why this one won.
"""

import os
from pathlib import Path

ENTRY = (
    "At 4 a.m. in Dieng, Indonesia, you climb through freezing mist to watch "
    "the sun crack open over a crater lake the colour of turquoise glass \u2014 "
    "and suddenly your flight home feels like the wrong direction."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    # Gate check, mirrored locally: valid UTF-8, 1-280 chars, not only
    # whitespace, no trailing newline in the file.
    text.encode("utf-8")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
