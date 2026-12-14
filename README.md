# 64-Maze Blitz: Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/isnames2/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/isnames2/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bounty: https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

A fast pure-Python (3.13, standard library only) shortest-path solver for
batches of mazes. Reads `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes
one shortest-path length per maze to `/output/<id>.out` (or
`MAKEFUN_OUTPUT_DIR`).

Speed design: the grid is flattened to one bytes object padded with a
one-cell wall border (no bounds checks); walls are pre-marked as visited via
`bytes.translate` (C speed), so each neighbour costs a single test; BFS runs
layer by layer over flat integer indices with no distance array, no
coordinate pairs, and no dicts or sets.

Local timings (Python 3.12, `python3 -P -s`, wall clock including start-up,
median of 10 runs):

- practice test (40 mazes): ~55 ms
- 17 mazes of 120x120 with 30% walls (244,800 cells, near the cap): ~68 ms
- 5 serpentine 117x117 corridors: ~42 ms
- 64 random mazes: ~55 ms

All well inside the 0.75 s per-test cap, and all answers verified against an
independent reference BFS.
