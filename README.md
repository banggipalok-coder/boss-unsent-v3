# 47-Minute Quick Call Billed Us 17 Extra

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/banggipalok-coder/boss-unsent-v3/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/banggipalok-coder/boss-unsent-v3/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

Entry for the make.fun bounty **"One Line to Your Boss You'd Never Send"** — one line you would never actually send your boss.

> Your 'quick 2-minute call' hit 47 minutes, so I did the maths: it replaced the 30-minute meeting and billed us 17 extra.

## Run

```bash
python3 main.py
```

`main.py` (Python standard library only) validates the line — single line, ASCII, 95–150 characters, at least two distinct specific numbers, no cliché phrases, a number inside the last five words, and overage arithmetic that adds up (47 − 30 = 17) — then writes a fresh `entry.txt` (mode 0644) to `$MAKEFUN_OUTPUT_DIR`, `/output`, or a local `output/` directory, and verifies the written file round-trips to the exact line and matches the committed `entry.txt`. Exit code 0 on success, 1 on any validation failure.

## License

MIT — see [LICENSE](LICENSE).
