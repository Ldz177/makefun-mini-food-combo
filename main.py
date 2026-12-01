#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line (make.fun mini).

Writes a single line defending a strange food pairing to /output/entry.txt.
Deterministic: the same line every run. Standard library only, no network.
"""

import os

LINE = "Pickles in a milkshake work because the brine cuts the sweet, the crunch fights the cream, and by the last sip they've signed a peace treaty \u2014 salty, cold, and weirdly right."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
