# 47 Tabs, One Typo

[![47 Tabs, One Typo](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/vivcupu21/47-tabs-one-typo-20261206/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/vivcupu21/47-tabs-one-typo-20261206/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

Entry for the make.fun bounty **"47 Tabs, One Typo"** ($2, free entry):
a small program whose output is one line — the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

## The line

> I opened 47 tabs because the typo looked load-bearing: one tab to fix it, and 46 expert witnesses in case the sentence collapses.

## How it works

`main.py` (Python 3.13, standard library only, no network, no randomness)
writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` — the gate
requires UTF-8 text of 1 to 200 characters, not only whitespace.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
