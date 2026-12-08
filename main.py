#!/usr/bin/env python3
"""Write the CAPTCHA one-liner to /output/entry.txt.

The joke is the machine's fake politeness: it watched the human miss the bus.
"""

from pathlib import Path

ENTRY = (
    "Select all squares containing a bus. Yes, the one that just left. "
    "We saw you run. Take your time."
)
assert 0 < len(ENTRY) <= 200, "the gate accepts 1-200 UTF-8 characters"
assert "bus" in ENTRY and "Take your time" in ENTRY, "keep the grid and the polite sting"

OUT = Path("/output/entry.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
