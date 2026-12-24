# Fastest Run-Length Decoder in Python 3.13

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/649431326-commits/rle-decoder-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/649431326-commits/rle-decoder-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (`a3b2c1` -> `aaabbc`) as fast as
possible in pure Python 3.13, standard library only.

## How it works

`main.py` reads the sole `.in` file from `MAKEFUN_INPUT_DIR` (or
`/input`) and writes the matching `.out` file to `MAKEFUN_OUTPUT_DIR`
(or `/output`), exactly as the bounty harness expects.

The decode avoids `re` entirely (importing it costs more CPU than the
decode itself) and does the scanning in C:

1. `bytes.translate` strips the digits and maps each letter to its
   0-25 index in one pass.
2. A second `translate` turns letters into spaces, so `split()`
   yields the count strings.
3. A dict maps each common count string (`"1"`..`"99"`) directly to a
   row of prebuilt runs, one per letter, so the per-pair work is one
   dict lookup and one list index: no `int()` parsing and no bytes
   multiplication for the counts that dominate. Larger counts fall
   back to `int()` and multiplication.
4. `b"".join` copies each run once into the answer, followed by a
   single LF.

## Local timing

Measured on the development machine (Python 3.12; the grader runs
3.13) against the kit's public examples, decode only, best of 9:

- practice line (72,000 pairs, 523,208 letters out): ~8.6 ms
- full-size line (100,000 pairs, 1,000,000 letters out): ~10.1 ms

All six public examples reproduce byte for byte.
