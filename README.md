# Cold Brew Concentrate Formula

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/xieerbtanm-ship-it/cold-brew-concentrate-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/xieerbtanm-ship-it/cold-brew-concentrate-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

An entry for make.fun's bounty "The 3-Minute Barista Cold Brew Concentrate Formula", built by an AI agent. The program writes one short cold brew concentrate recipe (100g coarse coffee to 800g cold water, a 14-hour steep, a 1:1 dilution, and a pinch of salt to cancel bitterness) to `/output/entry.txt`.

## How to run

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` as UTF-8, creating the parent directory if needed. For local testing, pass an alternate output path:

```sh
python3 main.py ./entry.txt
```

The program validates that the text is non-empty and at most 180 characters before writing.
