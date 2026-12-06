#!/usr/bin/env python3
"""Call the Bitcoin number — writes one Bitcoin price call to /output/entry.txt.

One definite price for 00:00 UTC on 8 December 2026 plus one sentence of
reasoning, for the make.fun "Call the Bitcoin number" bounty (program/v1).
"""

import os

ENTRY = (
    "Bitcoin is $42,370 at 00:00 UTC on 8 December 2026: with the Fed decision "
    "due 9 December, funds de-risk through the thin Sunday book and no US ETF "
    "flow can print before the 14:30 UTC open, so the post-flush bounce stalls "
    "below $43,000."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY)}")
    if ENTRY != ENTRY.strip() or not ENTRY:
        raise ValueError("entry must not be only whitespace")
    if "$" not in ENTRY or not any(ch.isdigit() for ch in ENTRY):
        raise ValueError("entry must name a definite dollar price")
    if not ENTRY.endswith("."):
        raise ValueError("entry must end with its single reasoning sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
