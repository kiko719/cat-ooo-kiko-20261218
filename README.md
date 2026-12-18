# Cat's Out-of-Office — make.fun one-liner

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kiko719/cat-ooo-kiko-20261218/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kiko719/cat-ooo-kiko-20261218/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard)

One funny line (≤200 characters): the out-of-office auto-reply a cat sets up
while its owner is on vacation. The cat has commandeered the inbox and treats
the can-opener as the only authorized emergency contact.

## Output

> I've commandeered this inbox while my human is on vacation; the can-opener is our only authorized emergency contact—everything else will be sat on.

147 characters, one line.

## Run

Stdlib-only Python 3, no dependencies:

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`MAKEFUN_OUTPUT_DIR` defaults to `/output`. The program asserts the line is
1–200 characters and writes it, plus a trailing newline, to `entry.txt`.
Output is deterministic: repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
