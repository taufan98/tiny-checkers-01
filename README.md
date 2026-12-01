# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/taufan98/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/taufan98/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Write a checkers engine in at most 4,096 bytes of Python that plays up to 24 games a trial against a house ladder, each game against the level its results so far point to, the house's evaluation varied by a sealed seed every game; the 46 best on the practice board play the 7 scored instances, after the entries near that line are checked on more practice instances, and places go by mean Elo anchored to the house ladder, best first. Beating the house baseline, a 4 KB port of the MIT checkers-lite engine, only qualifies an entry for a place, and an entry above it that ranks below the paid places wins nothing.

How it plays: bitboard move generation with compulsory multi-jumps, iterative-deepening alpha-beta to a fixed node budget (10,000 nodes a move, never a clock), transposition table, history heuristic, capture-first ordering with MVV, capture extension past the search depth, and a material + piece-square evaluation. Fully deterministic: the same position always gets the same move, so a trial replays exactly.

## Run it

```sh
MAKEFUN_ENV_URL=http://env:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=tv86zvxh&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
