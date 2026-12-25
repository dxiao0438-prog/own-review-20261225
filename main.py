"""Funniest one-line review of my own life in 2026.

Writes a single sentence to /output/entry.txt. The line is fixed, so
every run produces byte-identical output: no clock, no network, no
input, no randomness.
"""

import os

LINE = (
    "2/5 stars: in 2026 I paid for a gym membership, a planner, and a "
    "meditation app, then got my only real workout hauling takeout up "
    "three flights to eat in bed."
)


def main():
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
