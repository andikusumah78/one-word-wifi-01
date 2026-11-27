#!/usr/bin/env python3
"""Write the entry word for make.fun's 'One Word for Your Wi-Fi' bounty.

One word, 1-20 characters: the funniest, truest description of home Wi-Fi.
Writes it to /output/entry.txt.
"""

import os

ENTRY = "Schrodinger"

# The bounty gate accepts 1-20 characters of non-blank UTF-8 text.
# Fail loudly here instead of shipping an entry the gate would refuse.
assert 1 <= len(ENTRY) <= 20 and ENTRY.strip(), "entry word outside the 1-20 char gate"
assert " " not in ENTRY, "entry must be a single word"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
