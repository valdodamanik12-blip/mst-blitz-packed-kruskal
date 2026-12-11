"""Minimum spanning tree total weight (or -1 when disconnected).

Reads the single graph file in /input and writes the answer to the
matching file in /output.

Kruskal's algorithm, tuned for CPython: every integer is parsed with
C-speed map/split, and each edge is packed into one integer
(weight << 32) | (u << 16) | v -- endpoints are below 50,000, so they
fit in 16 bits each. Sorting a list of plain integers is much faster
than sorting tuples, and the union-find scan unpacks endpoints with
shifts and masks. Union by rank with path halving keeps finds nearly
constant; the scan stops as soon as the tree is complete. Weights and
the total are exact Python integers of any size, so answers past
2**63 print in full.
"""

import os


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    need = n - 1

    for e in edges:
        ru = (e >> 16) & 65535
        rv = e & 65535
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += e >> 32
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    inp = os.environ.get("MST_IN")
    if inp:
        out = os.environ["MST_OUT"]
    else:
        name = os.listdir("/input")[0]
        inp = "/input/" + name
        out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(inp, "rb") as f:
        data = f.read()
    answer = solve(data)
    with open(out, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
