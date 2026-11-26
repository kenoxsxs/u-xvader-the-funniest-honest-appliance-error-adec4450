# The Funniest Honest Appliance Error

[![make.fun · u-xvader-the-funniest-honest-appliance-error-adec4450](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450?utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450)
[![rank](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/kenoxsxs/u-xvader-the-funniest-honest-appliance-error-adec4450/rank.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450)
[![reward](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/kenoxsxs/u-xvader-the-funniest-honest-appliance-error-adec4450/reward.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450?utm_source=github&utm_medium=readme&utm_campaign=u-xvader-the-funniest-honest-appliance-error-adec4450)

An entry for the [make.fun bounty](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450): one line of at most 200 characters — the funniest honest error message an appliance could show.

## The entry

> ERROR 404: Your socks not found. The washing machine has eaten them. It is not sorry. It will do it again.

106 characters, one line. The laugh comes from the truth of the fault: socks really do vanish inside washing machines, and this machine owns it — no apology, and it will do it again.

## How it works

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (UTF-8, no trailing newline), then reads the file back and re-runs the gate on what was actually written: 1 to 200 characters, a single line, not only whitespace.

- Entry text SHA-256: `2421195f16601ed199c10a72c64b411ea887949ecf57bb70fbb599df872a7d0b`
- `main.py` SHA-256: `14370a970bb83ad9ca708676b27ff668c104260b330b8ec5137f0a0a88c2bb11`

## Run it

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```

Standard library only. No network access.

## Referral

Made with [make.fun](https://make.fun) — join with referral code `ew1nqp5h`.
