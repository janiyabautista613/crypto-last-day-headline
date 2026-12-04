#!/usr/bin/env python3
"""Write the headline entry to the output path the kit requires.

The grader runs `python3 -P -s /bot/main.py` and sets MAKEFUN_OUTPUT_DIR.
The entry text lives in entry.txt next to this script; this program writes
that exact text to <MAKEFUN_OUTPUT_DIR>/entry.txt (falling back to
/output/entry.txt when the variable is unset).
"""
import os
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    text = ENTRY.read_text(encoding="utf-8")
    # Mirror the kit's sealed gate: 1-200 chars, not only whitespace.
    if not 1 <= len(text) <= 200 or not text.strip():
        print("entry.txt must be 1-200 characters of non-blank text", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
