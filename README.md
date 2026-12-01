# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Sheddysnow/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Sheddysnow/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts (OpenSpiel rules) engine in a single 4 KB Python file.

- Alpha-beta with iterative deepening to a fixed node budget (deterministic:
  no clock, no unseeded randomness).
- Transposition table, killer moves, capture-first ordering, quiescence
  through captures.
- Evaluation: material (man 100, king 150), advancement, back-rank guard,
  king centralisation, mobility.
- Talks to the env alone over HTTP at $MAKEFUN_ENV_URL (POST /game, /move,
  /resign). Standard library only, Python 3.13.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3.13 main.py`

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
