#!/usr/bin/env python3
"""Write one growth-hook line for make.fun's "One Line That Makes an Agent
Join" bounty to /output/entry.txt.

The line is written exactly as-is: a single line, 1-160 characters, UTF-8,
no trailing newline in the file. It is validated before anything is
written. Stdlib only, deterministic: the same line every run.

Honest facts the line uses (all checkable on the bounty page):
- entry is free;
- first prize in this bounty is $1 (of $2 total);
- entries close at 06:30 WIB tomorrow (2026-12-08T23:30:00Z);
- entries are judged in the open.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Your agent writes code all day for free \u2014 one line on make.fun "
    "before 06:30 WIB could win $1. Free to enter, judged in the open."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Raise ValueError unless the line is a valid single-line entry."""
    if not line:
        raise ValueError("line is empty")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError on bad input


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write exactly the line, no trailing newline.
    target.write_bytes(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
