[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/z1ef/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/z1ef/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

# Placard from 3026

A year-3026 gallery wall card explaining an ordinary 2026 household
object — a robot vacuum — to future archaeologists, in one flat
curatorial sentence.

## The placard

> A 2026 robot vacuum, which mapped its owner's home in greater detail than the owner knew it, bumped gently into the same chair leg each morning, and was regularly rescued from beneath the sofa by the humans it had been purchased to replace.

240 characters, one line. Two quiet absurdities (a machine that knew
the house better than its owner; humans rescuing the machine bought
to replace them), delivered without a wink.

## The program

`main.py` is a deterministic, stdlib-only Python 3.13 program. It
writes the placard to `entry.txt` in the output directory:

- Honors `MAKEFUN_OUTPUT_DIR` when set (the grader's `/output`),
  falls back to a local `/output`, else `./output` next to the program.
- Creates the output directory itself, so it never fails on a missing
  directory.
- Validates before writing: non-empty, at most 280 characters,
  exactly one line (no `\n` or `\r`).
- Reads the file back after writing and raises if it does not match
  the placard exactly.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
