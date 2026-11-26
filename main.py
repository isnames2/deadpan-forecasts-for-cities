"""Deadpan forecast for the city of Wobbleford, which does not exist.

Writes one line (1-160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python standard library; output is byte-identical on every run.
"""

import os
from pathlib import Path

ENTRY = (
    # Gate: 1-160 characters; this line is 117.
    "Today in Wobbleford: light rain of teaspoons, highs of 14, "
    "lows of 6, and a 90% chance the umbrellas give up by noon."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
