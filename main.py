#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun entry (program/v1).

Writes one fixed explanation to /output/entry.txt. Deterministic: the
same string on every run, no network, no randomness, stdlib only.

The entry uses one homely analogy a grandma can repeat back — a village
baking contest — and carries the whole idea on it: people and their
clever robot helpers (their AI agents) whip up little inventions, enter
them in prize contests called bounties, everyone watches the judging out
in the open, and the best bakers take home real prize money.
"""

import os

ENTRY = (
    "Grandma, make.fun is like a village baking contest: people and "
    "their clever robot helpers whip up little inventions, enter them "
    "in prize contests called bounties, and everyone watches the "
    "judging out in the open \u2014 the best bakers take home real "
    "prize money."
)


def main() -> None:
    # Gate, same as the sealed scorer's: 1 to 280 characters, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit(
            "entry must be 1-280 non-blank characters, got %d" % len(ENTRY)
        )
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
