[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/akibaratakusei520-source/oneliner-last-words-makefun/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/akibaratakusei520-source/oneliner-last-words-makefun/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

# Last Words at 1 Percent

A phone battery clinging to its last percent of charge gets the final
word — and instead of drama, it offers a small confession. It regrets
nothing, except every software update it kept putting off until now.
The joke lands because we have all been that phone: the update prompt
appears, we tap "later", and later eventually runs out.

## The line

> Battery at 1%. My final words: I regret nothing — except all those updates I postponed until now.

## Run it

```sh
python3 main.py
```

This writes the line to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

## How it works

`main.py` keeps the line in a single `LINE` constant, resolves the
output folder from the `MAKEFUN_OUTPUT_DIR` environment variable, and
writes the line plus a trailing newline to `entry.txt`. A small guard
checks the line really is one line before anything is written, so a
stray newline can never slip into the entry.
