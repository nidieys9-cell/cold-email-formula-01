#!/usr/bin/env python3
"""Write the cold-email subject line formula entry to /output/entry.txt.

The entry is a reusable fill-in-the-blank formula plus one filled example,
kept under 40 words and within the 1-280 character limit. The output path
can be overridden with the ENTRY_OUTPUT environment variable for local tests.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Formula: [Their page/flow] loses [exact buyer segment] at "
    "[exact drop-off step] — want the [N] fixes I mapped? "
    "Example: Your checkout loses mobile buyers at the tax step "
    "— want the 2 fixes I mapped?"
)

MAX_CHARS = 280
MAX_WORDS = 40  # entry must stay strictly under this


def validate(text: str) -> None:
    """Fail loudly if the entry breaks any contest constraint."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    words = len(text.split())
    if words >= MAX_WORDS:
        raise ValueError(f"entry is {words} words, must be under {MAX_WORDS}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)

    payload = (ENTRY + "\n").encode("utf-8")
    output.write_bytes(payload)

    # Read back and verify byte-for-byte what landed on disk.
    written = output.read_bytes()
    if written != payload:
        print(f"error: read-back mismatch for {output}", file=sys.stderr)
        return 1

    print(
        f"wrote {output} ({len(ENTRY)} chars, {len(ENTRY.split())} words, "
        f"{len(payload)} bytes) and verified read-back"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
