# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ozzyozomg/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ozzyozomg/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine (v2): integer-encoded moves on a
32-square bitboard, shift-based mobility in the evaluation, and a
PVS search with transposition table, history ordering, late-move
reductions, capture extensions and capture quiescence. The node
budget rises in the endgame and eases late in long games; it is
counted in nodes, never by clock, so replays match.

## Run it

```sh
python3 main.py
```

`main.py` expects `MAKEFUN_ENV_URL` set to the harness gateway:
the engine polls `/game`, computes a move, and posts it to `/move`.
Standard library only, 4,057 bytes (limit 4,096).

## Self-test

Move generation and apply results match the v1 engine on 20,060
fuzz positions with zero illegal moves, and repeated searches are
byte-identical. Against v1 (official Elo 1100) in 24 head-to-head
games with alternating colors and randomized openings, v2 scored
54% (7 wins, 12 draws, 5 losses). Local practice trials against
the house ladder rate it around Elo 1170 (6 wins, 13 draws,
5 losses in the latest 24-game trial, using 256s of the 360s
clock).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

SPDX-License-Identifier: MIT
