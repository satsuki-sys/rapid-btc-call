#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed Bitcoin price call.

Stdlib only. Writes a single line (1-160 chars) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin breaks $42,000 within 48 hours: a 13% one-day flush with no "
    "dip bid yet leaves forced sellers in charge and the next stop lower, "
    "not a bounce."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
