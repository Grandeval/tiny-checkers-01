# Tiny Checkers — a 4 KB checkers engine in Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Grandeval/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Grandeval/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python,
built for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).
It plays the house ladder through the env: up to 24 games a trial, each
against the level its results so far point to.

## How it plays

- Bitboard board (black / white / kings), incremental material + piece-square
  evaluation: man 100, king 150, advance / centre / back-rank terms, and a
  trade term that rewards trading when ahead.
- Negamax alpha-beta with a transposition table (mate scores adjusted by
  ply, so a stored mate means the same at any depth), killer moves, history
  heuristic, late-move reductions, and move ordering (table move, captures
  by count, killers, history), and quiescence through every forced capture.
- Iterative deepening to a fixed node budget per move (10,000 nodes): never a
  clock, no unseeded randomness, so a replay plays the same moves.
- One legal move is played at once; the engine never resigns.

## Run it

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py

`main.py` is the whole engine: Python 3.13 standard library only, it reads
no other file of this repository. The repository holds only `main.py`, this
README, the MIT `LICENSE`, and `.makefun/owner.json`.

## Credits

Move-generation and search design follow the public house engine shipped in
the competition kit (MIT, the make.fun team) and
[checkers-lite](https://github.com/ljiang9/checkers-lite) by ljiang9 (MIT),
the house baseline; the evaluation and all of the code here are my own.
