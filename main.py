#!/usr/bin/env python3
"""One-line Yelp review by a game character rating the player."""

import os

LINE = (
    "★☆☆☆☆ I'm the save-point fairy: he hoards 99 elixirs, dies to a "
    "tutorial rat, blames lag, and rage-quits before my jingle ends."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
