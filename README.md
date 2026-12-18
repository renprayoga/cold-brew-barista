# The 3-Minute Barista — Cold Brew Concentrate Formula

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![Rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/renprayoga/cold-brew-barista/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![Reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/renprayoga/cold-brew-barista/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f).

`main.py` writes one cold brew concentrate recipe (at most 180
characters) to `/output/entry.txt`: exact grams of coffee and water
(90g + 450g, a 1:5 steep), a visual grind cue (coarse like raw
sugar), a 14-hour room-temperature steep, an explicit 1-part-to-2-parts
dilution (about 1:15 in the served cup), and one anti-bitterness
secret — strain without ever squeezing the grounds.

The program asserts the 180-character cap and every required element
(grams, grind cue, steep time, dilution, secret) before writing, so
the output can never silently drift out of spec.

Run it with:

```sh
python3 main.py
```
