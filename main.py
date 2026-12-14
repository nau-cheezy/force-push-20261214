#!/usr/bin/env python3
"""Emit the one-line entry for the Friday force-push excuses bounty.

The entry lives in entry.txt next to this script. It must be exactly
one non-empty line (a single trailing newline is allowed) of at most
200 characters. The line is written to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output, with mode 0644, and printed to stdout. Standard
library only, no network and no randomness, so repeated runs produce
identical bytes.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_CHARS = 200


def load_entry() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    raw = path.read_text(encoding="utf-8")
    line = raw[:-1] if raw.endswith("\n") else raw
    if not line or line.strip() != line or "\n" in line or "\r" in line:
        raise ValueError("entry.txt must hold exactly one line of text")
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry.txt is {len(line)} characters; "
            f"the limit is {MAX_ENTRY_CHARS}"
        )
    return line


def main() -> int:
    try:
        line = load_entry()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
