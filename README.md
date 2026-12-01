# Tiny Checkers — a 4 KB checkers engine

A checkers engine in under 4,096 bytes of Python 3.13 (standard library
only) for the make.fun bounty "The strongest checkers engine in 4 KB of
Python". It plays English draughts (OpenSpiel dialect) against the house
ladder through the env at `MAKEFUN_ENV_URL`.

How it plays: bitboard move generation with compulsory multi-jumps,
iterative-deepening alpha-beta to a fixed node budget (8,000 nodes a move,
never a clock), transposition table, history heuristic, capture-first
ordering with MVV, capture extension past the search depth, and a
material + piece-square evaluation. Fully deterministic: the same
position always gets the same move, so a trial replays exactly.

Run it: `MAKEFUN_ENV_URL=http://env:8080 python3 main.py`
