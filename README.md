# make-fun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kristinwinfredgi705-ship-it/make-fun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kristinwinfredgi705-ship-it/make-fun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum-spanning-tree solver built for speed in pure Python 3.13
(standard library only, no network). It reads one weighted undirected graph
— up to 50,000 vertices and 100,000 edges, weights below 2^62 — and writes
the exact total weight of a minimum spanning tree, or `-1` when the graph
is not connected.

The solver runs Kruskal's algorithm tuned for constant factors: the input
is parsed in bulk from raw bytes, edges are sorted by weight with the
built-in sort, and a union-find forest with path halving and union by size
scans them once, stopping the moment the tree is complete. On a dense
graph (far more edges than vertices) only the lightest edges are popped
from a heap instead of sorting them all, with a sorted scan as the
fallback if popping runs long. A single vertex answers `0`, and a graph
with fewer edges than a tree needs answers `-1`, both settled from the
header alone. All arithmetic uses exact Python integers, so totals beyond
2^63 are written in full; loops and repeated edges are handled naturally.

## Run it

Place one graph file in `/input` (or the directory named by
`MAKEFUN_INPUT_DIR`; likewise `MAKEFUN_OUTPUT_DIR` for the answer, falling
back to `/output`) — first line `n m`, then `m` lines of `u v w` with
0-based vertices — then:

```sh
python3 main.py
```

The answer is written as one line to the matching file in `/output`
(for example `/input/case.in` produces `/output/case.out`).

---

Entered on [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).
