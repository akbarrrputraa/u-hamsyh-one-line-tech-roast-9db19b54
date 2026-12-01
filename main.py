#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes a single roast line about technology/AI to /output/entry.txt.
Deterministic: the same line every run, stdlib only, no network, no input.
"""

import os

ROAST = "I trained my model on my inbox; now it replies 'per my last email' to my own mother."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The sealed gate accepts UTF-8 text of 1 to 160 chars, not only whitespace.
    line = ROAST.strip()
    if not 1 <= len(line) <= 160 or not line.strip():
        raise ValueError("roast line fails the 1-160 char gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
