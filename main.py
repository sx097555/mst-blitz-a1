"""Minimum spanning tree solver (Kruskal, exact integer weights).

Reads the graph from /input/<id>.in and writes the MST total weight (or -1
when disconnected) to /output/<id>.out; falls back to stdin/stdout when no
/input file is present. Weights are exact Python ints (up to 2**62 - 1 per
edge, totals past 2**63); no floating point anywhere.

Speed tricks: edges are packed into single ints (w << 32 | u << 16 | v) so
the sort compares plain ints instead of tuples, and union-find uses
path halving with union by size, all inlined in one loop.
"""

import os
import sys


def main():
    names = []
    try:
        names = os.listdir("/input")
    except OSError:
        pass
    out_path = None
    if names:
        in_path = "/input/" + names[0]
        stem = names[0][:-3] if names[0].endswith(".in") else names[0]
        out_path = "/output/" + stem + ".out"
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        # pack (w,u,v) into one int: w<<32 | u<<16 | v  (u,v < 2**16)
        edges = [(w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs)]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            pu = u
            while par[pu] != pu:
                par[pu] = par[par[pu]]
                pu = par[pu]
            pv = v
            while par[pv] != pv:
                par[pv] = par[par[pv]]
                pv = par[pv]
            if pu != pv:
                if sz[pu] < sz[pv]:
                    pu, pv = pv, pu
                par[pv] = pu
                sz[pu] += sz[pv]
                total += e >> 32
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    out = str(ans).encode() + b"\n"
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
