# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ozzyozomg/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ozzyozomg/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine (v3): integer-encoded moves on a
32-square bitboard with a shift-based capture precheck that skips
the jump search on quiet positions, so the same node budget buys
roughly twice the search speed of v2. The evaluation adds runaway
(passed) man bonuses from precomputed forward cones, endgame
mobility scaling and a pure-king majority term on top of material,
advancement and king-centralization tables. Search is PVS with a
transposition table, late-move reductions and capture quiescence;
the node budget is counted in nodes, never by clock, so replays
match exactly.

## Run it

```sh
python3 main.py
```

`main.py` expects `MAKEFUN_ENV_URL` set to the harness gateway:
the engine polls `/game`, computes a move, and posts it to `/move`.
Standard library only, 4,094 bytes (limit 4,096).

## Self-test

Move generation and apply results match the v2 engine on 10,000
random fuzz games (670,112 positions) with zero illegal moves, and
repeated searches are byte-identical. Against v2 (official Elo
1133) in 40 full-budget head-to-head games with alternating colors
and randomized openings, v3 scored 56% (7 wins, 31 draws, 2
losses). A local practice trial against the house ladder rated it
Elo 1196 (2 wins, 17 draws, 5 losses) using 252s of the 360s
clock, with the replay matching byte for byte.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

SPDX-License-Identifier: MIT
