# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/taozhupipi/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/taozhupipi/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python, built for the
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)
tiny-checkers-01-run-20261201 bounty ($250 USDC).

## How it plays

- 32-square bitboard (four Python ints: black men/kings, white men/kings)
- Full American checkers rules: forced captures, multi-jumps, kings on
  crowning, no-move loss, 40-ply no-capture draw
- Negamax with alpha-beta, iterative deepening, transposition table,
  capture-only quiescence search and killer-move ordering
- Fixed node budgets per move (no wall-clock decisions), so every run is
  deterministic and byte-identical

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

Standard library only, Python 3.12+.
