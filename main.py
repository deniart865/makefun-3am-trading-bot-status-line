#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line entry.

Pure Python standard library, deterministic, no network. Writes the
tournament-winning 3 AM trading bot status line to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). See CANDIDATES.md and
TOURNAMENT.md for how the line was chosen.
"""
import os

ENTRY = (
    "3 AM update: I have checked the price 4,000 times tonight; "
    "it only moves when I look away, so I am now blinking in shifts."
)


def main():
    # Gate: UTF-8 text of 1-140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 1-140 character gate"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
