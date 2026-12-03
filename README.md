# Tiny Checkers Engine

![](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)[bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine: bitboard move generation with forced
captures and multi-jumps, PVS search with transposition table,
killers and history ordering, capture quiescence, and a
piece-square evaluation with endgame material amplification.
Search runs on a fixed node budget (never a clock) so replays match.
