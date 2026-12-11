#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late entry.

Writes one excuse for being late to /output/entry.txt — exactly the
text below, byte for byte. The joke: the alarm, the snooze button and
the traffic all conspire, so being late was a team decision.
"""

import os

ENTRY = (
    "My alarm and I had a disagreement. It said 7 a.m., I said five "
    "more minutes, and somehow the traffic agreed with me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
