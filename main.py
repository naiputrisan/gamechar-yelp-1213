#!/usr/bin/env python3
"""Write a one-line Yelp review by a game character rating their player."""

import os

LINE = (
    "★☆☆☆☆ — As his healer: he hoards 99 elixirs 'for a harder boss,' "
    "dies clutching every one, respawns, and buys 99 more. "
    "Sir, this is a pharmacy, not a personality."
)


def main() -> None:
    # Gate: exactly one line, 1..199 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, cap is 199"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
