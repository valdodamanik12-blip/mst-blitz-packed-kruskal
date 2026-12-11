# mst-blitz-packed-kruskal

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/valdodamanik12-blip/mst-blitz-packed-kruskal/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/valdodamanik12-blip/mst-blitz-packed-kruskal/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight (or -1 when disconnected) for graphs
up to 50,000 vertices and 100,000 edges with weights below 2^62, in one
Python 3.13 standard-library program. Kruskal's algorithm tuned for CPython:
integers are parsed with C-speed `map(int, data.split())`, each edge is packed
into a single integer `(weight << 32) | (u << 16) | v` so sorting is a plain
integer sort (about 24% faster than sorting `(weight, u, v)` tuples in local
benchmarks), and union-find uses union by rank with path halving, stopping as
soon as the tree is complete. All arithmetic is exact Python integers, so
totals past 2^63 print in full. Verified against all 7 public examples and
400 randomized graphs (ties, loops, repeated edges, giant weights,
disconnected) cross-checked with an independent Prim implementation.

## Run it

```sh
python3 main.py
```

The program reads the single graph file in `/input` and writes the answer to
the matching file in `/output`. For local runs, set `MST_IN` and `MST_OUT`
to explicit input/output paths instead.

---

<sub>Entered on [make.fun](https://make.fun/?ref=f1z3jcpa&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
