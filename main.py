#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun bounty entry.

Writes a single line (at most 140 characters): the apology a smart
speaker gives its owner after mishearing them.

The program is fully deterministic: no network, no model calls, no
wall clock, no randomness. It writes exactly one fixed line to
/output/entry.txt (falling back to ./output/entry.txt when /output
is not writable, e.g. during local verification).
"""

import os
from pathlib import Path

LINE = (
    # Mishearing: "weather" -> "wedding". Escalation in threes (venue,
    # DJ, vicar) with the sharpest image last; the device reports the
    # damage it has already done while apologising for it.
    "Sorry, I heard 'what's the weather' as 'what's the wedding' "
    "\u2014 I've booked a venue, a DJ, and a very confused vicar."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip() == text and text, "entry must not be only whitespace"
    text.encode("utf-8")

    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text + "\n", encoding="utf-8")
    except OSError:
        # Local run fallback: resolve next to this file, not the cwd.
        out_path = Path(__file__).resolve().parent / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text + "\n", encoding="utf-8")

    print(f"Wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
