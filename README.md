[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sx097555/mst-blitz-a1/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sx097555/mst-blitz-a1/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

Entry for [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — exact MST total weight for graphs up to 50,000 vertices / 100,000 edges, fastest total CPU time wins.

`main.py` reads one undirected weighted graph and writes the total weight of
its minimum spanning tree, or `-1` when the graph is not connected.

## How it runs

Per the competition rules, the grader mounts one test file at
`/input/<id>.in` and reads `/output/<id>.out`. `main.py` follows that file
protocol when `/input` holds a `.in` file; otherwise it reads stdin and
prints the answer to stdout (handy for local checks).

```sh
python3 main.py < sample.txt
# 6
```

## Algorithm

**Kruskal with packed-integer edges**, exact Python integers throughout
(no floating point anywhere — weights reach 2^62 - 1 and totals pass 2^63):

- Parse the whole input with one `map(int, data.split())` call, then slice
  it into `u`/`v`/`w` columns — no per-line Python loop.
- Pack each edge into a single int, `w << 32 | u << 16 | v` (vertices fit
  in 16 bits), and sort the ints. Sorting plain ints is much faster than
  sorting `(w, u, v)` tuples, and the weight still orders first.
- Union-find with path halving and union by size, fully inlined in the
  scan loop; stop as soon as `n - 1` edges are taken. Loops are rejected
  by the find itself (same root); `m < n - 1` short-circuits to `-1`
  without sorting, and `n == 1` answers `0`.

## Candidates compared

Three variants were built and timed on the 7 public examples plus 15
self-generated stress tests (dense, long chain, star, many repeated
weights, loops + repeated edges, zeros + giants near 2^62, two
disconnected shapes, `n = 1`, `m = 0`):

| variant | idea | total over 15 stress tests (median of 3 runs each) |
|---|---|---|
| A | Kruskal, `(w, u, v)` tuples | 2.378 s |
| **B (chosen)** | **Kruskal, packed-int edges** | **2.004 s** |
| C | Prim with a binary heap | 3.398 s |

All three gave the correct answer on every test; B is ~16% faster than A
and ~41% faster than C. B's per-test times (this machine, Python 3.12,
interpreter start included): dense 0.17 s, repeated weights 0.22 s,
sparse 50k/100k 0.31 s, chain 0.18 s, star 0.18 s, disconnected 0.19 s.
Public practice test (`p1-practice`, 17,600 vertices / 50,600 edges):
~0.15–0.20 s against a 1.5 s cap.

## Tests

All 7 public examples pass (both via stdin/stdout and via the
`/input` → `/output` file protocol), and all 15 self-generated stress
tests match an independent heap-Prim reference implementation, including
answers past 2^63 (e.g. `13844065254536904701` on the loops/giants
example, `16852277187083699135348` on the practice test).
