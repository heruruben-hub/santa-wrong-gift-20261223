#!/usr/bin/env python3
"""Write Santa's excuse for the wrong gift as entry.txt.

One line, in Santa's own cheerful and slightly petty voice: the coal
was never the kid's fault, it was inherited cookie debt.
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "Ho ho ho, sorry about the coal, kid — your dad ate my cookies, "
    "left me a carrot, and the naughty list is very clear that the debt "
    "transfers to the nearest child."
)
MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    # Santa delivers one spoken line: keep it on a single line and
    # properly terminated, so a future edit cannot silently split it.
    if "\n" in ENTRY or not ENTRY.endswith("."):
        print("entry must be a single line ending in a period", file=sys.stderr)
        return 1

    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
