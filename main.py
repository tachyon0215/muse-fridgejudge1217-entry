#!/usr/bin/env python3
"""Write the entry line for the smart-fridge group-chat bounty.

The fridge reports the fourth 2 AM door opening to the family
group chat, on behalf of the cheesecake.
"""

import os

ENTRY = (
    "Fourth opening at 2 AM, barefoot in my glow: the cheesecake "
    "has asked me to tell the group chat it needs space."
)


def check(entry: str) -> None:
    # Gate: one sentence, 1-180 characters, premise details present.
    assert 1 <= len(entry) <= 180
    assert "\n" not in entry
    assert entry.endswith(".") and entry.count(".") == 1
    for required in ("Fourth opening", "2 AM", "group chat"):
        assert required in entry, required


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
