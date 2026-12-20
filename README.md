# 2x2 Cube Blitz: Fastest Optimal Solver

[![make.fun · u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)
[![rank](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b/houzhongyu/cube2-blitz-solver-20261220/rank.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)
[![reward](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b/houzhongyu/cube2-blitz-solver-20261220/reward.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)

Exact optimal 2x2x2 pocket cube (`U`, `R`, `F` half-turn metric) solver in Python 3.13 standard library using 7-byte inverse-corner `bytes.translate` tables, pre-composed 2-move tables, algebraic cancellation/reduction shortcuts for `N <= 4`, and C-speed `set.isdisjoint(map(...))` meet-in-the-middle search.

## Run

```bash
python3 -P -s main.py
```
