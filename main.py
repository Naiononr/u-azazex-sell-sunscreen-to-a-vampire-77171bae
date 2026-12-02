#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one line, written to /output/entry.txt."""

import os

LINE = "Vampires are immortal, not itch-proof \u2014 skip the SPF 50 and you'll spend the next four centuries scratching."
# Gate: /output/entry.txt must be UTF-8, 1-199 chars, one line, no trailing newline.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
