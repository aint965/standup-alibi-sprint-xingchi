#!/usr/bin/env python3
"""Standup Alibi Sprint — one funny one-line excuse for missing the
morning standup meeting.

Deterministic: no network, no randomness, no input. Writes the single
excuse line to /output/entry.txt.

Run: python3 main.py
"""

import os

EXCUSE = (
    "I lost a staring contest with a goose in the car park, "
    "so I hid behind a bin until standup was over."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
