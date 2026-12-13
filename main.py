#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ Died clutching 99 full-heal potions saved 'for the final boss.' "
    "That was the final boss. He had 12 HP. Would not be played by again. "
    "— Your level-80 hero"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip()
    assert LINE.startswith("★☆☆☆☆")  # one-star verdict, frosty on purpose
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
