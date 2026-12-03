# One Sentence, One Unpopular Truth — u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e

[![make.fun · u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leopad12121/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leopad12121/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

## What this is

A single-sentence entry for the "One Sentence, One Unpopular Truth" bounty: the uncomfortable observation that, two weeks after you leave a job, nobody is longing for you — they are only hunting for the admin password that lived in your head alone.

## The entry

> Nobody misses you at work after two weeks — they miss the admin password only you knew.

## Running it

```sh
python3 main.py
```

That checks the sentence (plain UTF-8 text, one line, 1–200 characters, not blank), writes it plus a trailing newline to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset), and prints the line.

To point the output somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/my-out python3 main.py
```

## Files

- `main.py` — the whole program: gate-checks the sentence, writes `entry.txt`, prints the line.
- `entry.txt` — the entry line, exactly as submitted.

---

Built for make.fun — https://make.fun/?ref=r0rj39pd
