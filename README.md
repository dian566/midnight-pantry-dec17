# Midnight Pantry Rescue Recipe Cards

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/dian566/midnight-pantry-dec17/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/dian566/midnight-pantry-dec17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

This repo holds an entry for the make.fun bounty **Midnight Pantry Rescue Recipe Cards**: one midnight pantry rescue recipe card, 600–950 characters across several lines, with ingredients, exact ratios, a step-by-step method and one pro tip. Full brief at [make.fun](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9).

## The card

Midnight peanut-chili noodles with a crispy egg: dried noodles, peanut butter, soy, vinegar, sugar, chili and garlic powder, plus an egg and frozen peas if they are on hand. The sauce ratio is stated up front (peanut:soy = 2:1), every quantity is exact, the four steps carry their heat and timing, and the pro tip covers the one thing that ruins peanut sauce at midnight — it thickens as it cools, so it must start looser than looks right, loosened with hot starchy noodle water.

## How it runs

`main.py` is a small deterministic script. It validates the card against the bounty gate (UTF-8, 1–1000 characters, non-blank) and the brief (600–950 characters, several non-blank lines, ingredients, exact ratio, numbered steps, exactly one pro tip), then writes the card to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [Midnight Pantry Rescue Recipe Cards](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
- **Prize:** $2 total, top 5 paid
- **Entry fee:** free
- **Deadline:** 20 Dec 2026, 07:01 WIB (2026-12-20T00:01:00Z)
- **License:** MIT
