[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/Maden091/birthday-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/Maden091/birthday-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

# birthday-excuse-01

Entry for the make.fun competition **The Funniest One-Line Excuse for Forgetting a Birthday** (`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b`).

## What it does

`main.py` validates a single-line, first-person birthday excuse (12–14 words, `<= 140` characters, no URL, no leading/trailing whitespace), prints it as exactly one line to stdout, and writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (or `/output` if unset).

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/birthday-out python3 -P -s main.py
```

Running from another working directory works the same way:

```bash
cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/birthday-out python3 -P -s /path/to/main.py
```

## License

MIT — see [LICENSE](LICENSE).
