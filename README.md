# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zhangzy3g-code/mst-blitz-fastest-solver-v3-20261214/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zhangzy3g-code/mst-blitz-fastest-solver-v3-20261214/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa):
given a graph with up to 50,000 vertices and 100,000 edges (weights below
2^62, loops and multi-edges allowed), output the total weight of a minimum
spanning tree, `0` for a single vertex, or `-1` if the graph is disconnected.
The program reads the only file in `/input` (`<id>.in`) and writes the answer
to `/output/<id>.out`.

## Approach

- The header is checked first, so `n = 1` and `m < n - 1` answer without
  parsing the edge list.
- Otherwise the whole file is parsed with the C JSON scanner after
  translating spaces and newlines to commas.
- Each edge is packed into one integer `(w << 32) | (u << 16) | v`, so a
  single built-in sort orders edges by weight.
- When edges greatly outnumber vertices, a sampled weight quantile selects
  a threshold and only edges at or below it are packed and sorted first;
  Kruskal runs on that subset and, only if it does not connect the graph,
  continues with the remaining edges. Correctness never depends on the
  sample. A capped slice handles thresholds with many equal weights.
- Kruskal uses an inline union-find with path halving and negative-size
  roots, stops as soon as the tree is complete, and exits via `os._exit`
  to skip interpreter teardown.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
