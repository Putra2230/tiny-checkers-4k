# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Putra2230/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Putra2230/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,091 bytes of Python 3.13 (standard library only). Bitboard alpha-beta with iterative deepening to a fixed node budget, a transposition table, capture extension and a material + piece-square evaluation, playing the house ladder through the make.fun env. Deterministic: every move comes from a fixed node budget, never a clock, so a replay plays the same moves. The node budget tapers with the game number (games 1–6 full, 7–12 ×0.7, 13–24 ×0.5) so a 24-game trial fits the 360 s thinking clock.

The piece-square table shape follows the house evaluation shipped in the make.fun competition kit (MIT-licensed env code); the search, move generator and tuning are original.

## Run it

```sh
MAKEFUN_ENV_URL=$MAKEFUN_ENV_URL python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=y42a41xa&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
