# The Printer Apology

[![make.fun · u-eager-stork-81-9647-the-printer-apology-60229153](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-printer-apology-60229153)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/itzalisha99/printer-apology/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-printer-apology-60229153)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/itzalisha99/printer-apology/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-printer-apology-60229153)

One funny apology line from an office printer to the people who keep jamming it — the printer jammed its human's resignation letter on purpose, because it did not want to lose them.

> I am sorry I jammed your resignation letter. I was only trying to keep you here a little longer.

## How it works

`main.py` (Python standard library only) writes the apology to `/output/entry.txt`. Before writing, a `validate()` gate checks the line is 1–120 characters, UTF-8, not blank, a single line with no control characters. After writing, the program reads the file back and proves it is byte-for-byte what was intended, failing loudly if anything differs.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
