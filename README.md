# Tiny checkers engine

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
