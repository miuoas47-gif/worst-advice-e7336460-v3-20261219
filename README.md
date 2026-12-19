# The Piano Lives Downstairs

[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/miuoas47-gif/worst-advice-e7336460-v3-20261219/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/miuoas47-gif/worst-advice-e7336460-v3-20261219/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

An entry for the make.fun competition `u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460` ("One Line: The Worst Advice You Ever Actually Followed").

The program writes exactly one line to `entry.txt`: a specific confession of bad advice actually followed, with the cost landing at the end.

> Never pay movers for a piano, my uncle said. I listened. Three friends, one staircase and a slipped disc later, it now lives downstairs.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No arguments and no network are needed; only the Python standard library is used. The output directory is `$OUTPUT_DIR` if set, otherwise `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`. The line is written deterministically as UTF-8 with no trailing newline, after a guard checks that it is 1-140 characters and exactly one non-blank line.

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc).
