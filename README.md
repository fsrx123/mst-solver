# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/fsrx123/mst-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/fsrx123/mst-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) by @fusu888.

## Approach

The solver computes the total weight of a minimum spanning tree using
**Kruskal's algorithm**: sort all edges by weight, then greedily add an
edge whenever its endpoints lie in different components, tracked by an
iterative union-find structure with path compression and union by size.
Loops are discarded up front, and repeated edges are handled naturally by
the sort. If fewer than `n - 1` edges are taken, the graph is disconnected
and the answer is `-1`. All arithmetic uses exact Python integers, so
weights beyond 2^63 are handled precisely.

Complexity is dominated by the edge sort, `O(m log m)`, with the
union-find operations running in near-constant amortized time. Input is
parsed in one fast pass over the raw bytes, so even the largest test
(50,000 vertices, 100,000 edges) is solved well within the time limit.

## Run

```sh
python3 main.py
```

For grading, the program reads the graph from `/input/<id>.in` and writes
the answer to `/output/<id>.out`. For local testing, the input and output
paths may also be passed as arguments:

```sh
python3 main.py input.in output.out
```

## Edge cases

- A single vertex with no edges is connected: the answer is `0`.
- A disconnected graph (including one with no edges and `n > 1`) yields `-1`.
- Self-loops are ignored, repeated edges are kept and the cheapest one wins,
  and zero-weight edges are handled like any other weight.
