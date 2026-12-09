# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kikuk00/makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kikuk00/makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact shortest-path solver for batches of grid mazes, written in
Python 3.13 with the standard library only.

## What it does

For each maze in a batch, `main.py` outputs the minimum number of
4-directional steps from `S` to `E`, or `-1` if `E` is unreachable.

## How it is fast

- **Bidirectional BFS**: the search grows from both `S` and `E` at once
  and stops the moment the two frontiers meet, so open grids and mazes
  where one side is trapped in a small pocket finish far sooner than a
  one-sided search. Each step expands the shallower side's frontier,
  which keeps the first meeting optimal.
- **Flat padded grid**: each maze is laid out once in a single
  `bytearray` with a wall border, so the hot loop needs no bounds
  checks at all.
- **No tuples, dicts or sets in the search**: cells are plain ints, the
  grid marks walls / open / reached-from-`S` / reached-from-`E`, and one
  signed int list holds both sides' distances. The whole input is split
  once with C-speed `bytes.split()`.

## I/O

Grading reads `/input/<id>.in` and writes `/output/<id>.out`. Standard
input / output work as a fallback (so the listing's sample check passes
too).

## Testing

All three public examples pass exactly, including the ~212,000-cell
practice test in about 50 ms of wall time on this machine (reference:
0.19–0.22 s on the graders). The solver was also checked against a
plain one-sided BFS on 4,000 random mazes (open, dense, serpentine,
pocketed, small and 120x120) with zero mismatches.
