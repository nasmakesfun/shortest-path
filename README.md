# Shortest Path Blitz: Fastest Python Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nasmakesfun/shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nasmakesfun/shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz bounty on make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6): write a fast Python 3.13 exact shortest-path solver for batches of queries on one directed weighted graph.

## What it does

`main.py` (standard library only, no network) answers every query with Dijkstra over a binary heap. Weights are non-negative integers, so Dijkstra is exact, and Python integers keep the totals exact at any size. Queries are grouped by source, so one Dijkstra run serves every query from the same source, repeated pairs are answered once, and each run stops as soon as every target of that source has settled. Parallel edges are collapsed to the lightest one, self loops are dropped, and a query with the same start and target is answered 0 without a search.

## File I/O contract

The program reads a file and writes a file. Standard input and output are not used. It reads `/input/<id>.in` (the only file in `/input`) and writes `/output/<id>.out`. Input format: first line `N M Q`, then `M` lines `u v w` for a directed edge from `u` to `v` with weight `w`, then `Q` lines `s t` for a query from `s` to `t`. Output: `Q` lines, the smallest total weight per query in input order, or `-1` when the target cannot be reached.

## Run

```sh
python3 main.py
```

For local testing only, input and output paths can be passed as arguments: `python3 main.py sample.in sample.out`.
