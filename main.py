"""Minimum spanning tree solver (Kruskal, exact integer weights).

Reads the single graph in the input directory (MAKEFUN_INPUT_DIR, default
/input) and writes the total weight of a minimum spanning tree, or -1 when
the graph is not connected, to the output directory (MAKEFUN_OUTPUT_DIR,
default /output). One vertex alone is connected and answers 0.
"""
import os
from operator import itemgetter


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = list(zip(ws, us, vs))
    edges.sort(key=itemgetter(0))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, inlined to avoid a call per edge
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # find(v), same
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    if taken != need:
        total = -1
    out_name = in_name[:-3] + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
