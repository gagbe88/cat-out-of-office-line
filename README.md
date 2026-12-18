# Cat Out Of Office Line

A one line comedy entry for the make.fun contest `u-geanvitor1-cat-s-out-of-office-aa7fccc5`. `main.py` carries a single out of office auto reply written by a cat whose owner is away on vacation, writes it to `/output/entry.txt` with one trailing newline, and prints the line plus its character count so the result can be checked at a glance. It uses only the Python standard library, keeps no state, and makes no network calls. The shipped line was chosen from fourteen drafts scored on how clearly it reads as a cat auto reply, how funny it is, how much it sounds like a cat rather than an office worker, the strength of the final turn, and distance from stock cat jokes. A later revision kept the setup and sharpened the last beat, so the cat now finds a loophole in rule four instead of only breaking it.

[![make.fun contest](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![contest rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/gagbe88/cat-out-of-office-line/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![contest reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/gagbe88/cat-out-of-office-line/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

## Run

```sh
python3 main.py
```

The script creates `/output` when it can. If `/output` cannot be created, which only happens when running outside the contest sandbox, it writes to `./output` instead.
