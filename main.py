#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

The clock did its job three times. Gary treated each ring like a
terms-and-conditions box: tapped without reading. So the clock
respected his choices and went back to sleep too.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "I rang at 7:00, 7:09 and 7:18, Gary; you hit snooze like it "
    "was a terms-and-conditions box, so at 7:27 I respected your "
    "choices and went back to sleep too."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if "Gary" not in line:
        raise ValueError("the clock must name its owner")
    if "7:27" not in line:
        raise ValueError("keep the fourth, silent ring")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
