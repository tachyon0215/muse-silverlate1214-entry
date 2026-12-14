#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun contest.

Contest: The Funniest One-Line Excuse for Being Late
Slug: u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9

The entry is a single line of text written to entry.txt inside the
directory given by MAKEFUN_OUTPUT_DIR (default: /output).
Only the Python standard library is used.
"""

import os
import sys

ENTRY_TEXT = (
    "Sorry I'm late — I got ready in record time, then spent ten minutes "
    "looking for the phone that was in my hand."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return text if it is a valid entry, otherwise raise ValueError."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank or whitespace only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, outside the 1-{MAX_CHARS} range")
    return text


def verify_written(path: str, expected: str) -> None:
    """Re-read the written file and confirm it round-trips exactly."""
    with open(path, "r", encoding="utf-8") as fh:
        raw = fh.read()
    if raw != expected + "\n":
        raise ValueError("written file does not match the validated entry")
    validate(raw.rstrip("\n"))


def main() -> int:
    text = validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    verify_written(out_path, text)
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
