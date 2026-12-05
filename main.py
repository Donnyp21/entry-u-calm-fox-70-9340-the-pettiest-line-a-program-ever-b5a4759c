#!/usr/bin/env python3
"""Entrypoint: write the pettiest line to the output directory.

The line is 73 characters, one sentence about the pettiest thing a
piece of software has ever done to a person:

    The printer waited until page 47 of 48, then asked for a
    firmware update.

The grievance is concrete and absurdly small: not a crash, not a
lost file, just a printer that held its complaint until the very
last page and then demanded a firmware update instead of finishing
the job. The exact numbers (47 of 48) make the pettiness visible
in the detail, and the twist lands in one line. This program writes
it byte-for-byte to entry.txt, so repeated runs produce identical
bytes. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "The printer waited until page 47 of 48, then asked for a firmware update.\n"

OUTPUT_NAME = "entry.txt"
HERE = Path(__file__).resolve().parent


def main():
    text = LINE
    if not (1 <= len(text.rstrip("\n")) <= 140):
        print(f"line wrong length: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = Path(out_dir) / OUTPUT_NAME
    dest.write_text(text, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != text:
        print(f"line copy mismatch: {dest}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(text.rstrip(chr(10)))} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
