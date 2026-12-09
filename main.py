#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single short line to /output/entry.txt: the funniest thing a
phone would say if it could talk.
"""

import os

LINE = (
    "He's still in bed. I just texted 'I'm five minutes away' for him. "
    "I lie better than he does."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
