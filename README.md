# Tiny Checkers — strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/iqbalbeladaz/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/iqbalbeladaz/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single 4,093-byte Python file
(`main.py`, standard library only) built for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

## How it plays

- Bitboard move generator with compulsory multi-jump capture sequences.
- Alpha-beta search to a fixed depth of 7 plies past the root move, with
  capture extension, a transposition table, killer moves and a history table.
- Evaluation: material (man 100, king 130) plus piece-square tables and a
  term that rewards the side ahead as pieces come off the board.
- Fully deterministic: fixed-depth search, no clock, no unseeded randomness.
- Talks to the game environment at `MAKEFUN_ENV_URL` and plays up to 24
  games per trial against the house ladder.

## Practice results (kit trial-0, local)

- Elo **1264** — 7 won, 14 drawn, 3 lost, including draws and wins against
  the depth-8 house engine.
- Depth-2 gauntlet (12 games): 11 won, 1 drawn, 0 lost — Elo 1300.

## License

MIT — see [LICENSE](LICENSE).
