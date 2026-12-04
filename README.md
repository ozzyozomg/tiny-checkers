# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ozzyozomg/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ozzyozomg/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine: bitboard move generation with forced
captures and multi-jumps, PVS search with transposition table,
killers and history ordering, capture quiescence, and a
piece-square evaluation with endgame material amplification.
Search runs on a fixed node budget (never a clock) so replays match.

## Run it

```sh
python3 main.py
```

`main.py` expects `MAKEFUN_ENV_URL` set to the harness gateway:
the engine polls `/game`, computes a move, and posts it to `/move`.
Standard library only, 4,085 bytes (limit 4,096).

## Self-test

Local grade-local practice trials rate it around Elo 1200
(trial-0: 1130, trial-1: 1267); 300 random fuzz games with zero
illegal moves, and replays are byte-identical.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

SPDX-License-Identifier: MIT
