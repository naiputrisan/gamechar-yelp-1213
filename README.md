# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/naiputrisan/gamechar-yelp-1213/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/naiputrisan/gamechar-yelp-1213/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp-style review, at most 199 characters, written by a video
game character rating the player who controls them — a long-suffering healer
whose player hoards every elixir for a harder boss that never comes.

## Run

```sh
python3 -P -s main.py
cat entry.txt
```

The program writes the line to `/output/entry.txt` when `/output` exists
(the grader sandbox), otherwise to `./entry.txt`, and asserts the line is a
single line of at most 199 characters before writing. No dependencies,
no network, deterministic output.
