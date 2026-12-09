#!/usr/bin/env python3
"""The Funniest Lazy One-Liner (make.fun).

Writes exactly one lazy one-liner, no longer than 200 characters,
to /output/entry.txt.
"""

import os

# One concrete mechanism (alarms), one measurable number (7, then an 8th),
# and a second beat that escalates instead of resolving: the guilt alarm
# gets snoozed too, so the laziness wins twice.
JOKE = (
    "I set 7 alarms to wake up early, slept through all 7, "
    "then set an 8th to remind me to feel guilty \u2014 and snoozed that one too."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert "\n" not in JOKE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
