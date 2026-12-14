"""Minimum Spanning Tree Blitz solver.

Reads the single graph file in /input (first line ``n m``, then m lines
``u v w`` with 0-based vertices and weights below 2**62) and writes one
line to the matching file in /output: the exact total weight of a minimum
spanning tree, or -1 when the graph is not connected.

Method: Kruskal's algorithm.  Edges are parsed in bulk, sorted by weight
with the built-in sort, and scanned once with a union-find forest that
uses path halving and union by size.  The scan stops as soon as n - 1
edges have joined the tree, so heavy edges past that point are never
touched.  On a dense graph (far more edges than vertices) the tree is
complete after only the lightest few thousand edges, so those are
popped from a heap instead of sorting every edge; if popping runs long
the remainder is sorted and scanned as usual, which bounds the worst
case.  All arithmetic is exact Python integer arithmetic, so totals
past 2**63 are written in full.  Standard library only, no network.
"""

from heapq import heapify, heappop
from operator import itemgetter
from os import environ, listdir


def solve(data):
    """Return the MST total weight for the graph encoded in ``data``.

    ``data`` is the raw input bytes.  Returns -1 for a disconnected
    graph and 0 for a single vertex.
    """
    # Peek at the header first: a lone vertex and a graph with fewer
    # edges than a tree needs are settled without parsing every edge.
    head = data[: data.find(b"\n")].split()
    n = int(head[0])
    if n == 1:
        return 0
    m = int(head[1])
    if m < n - 1:
        return -1

    nums = list(map(int, data.split()))
    # nums is [n, m, u0, v0, w0, u1, v1, w1, ...]; stride slices pull
    # out each column in C, and zip builds (weight, u, v) triples that
    # sort by weight first.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums

    parent = list(range(n))
    size = [1] * n
    need = n - 1

    if m > 10 * n:
        # Dense: heapify is linear and the tree completes after popping
        # only the lightest edges, well before a full sort would pay
        # off.  Ties break on endpoints, so the order is deterministic
        # (the total is the same for any tie order anyway).  If pops
        # run past the cap -- a dense graph that is disconnected, say
        # -- sorting the rest is cheaper than popping it all.
        heapify(edges)
        total = 0
        cap = m // 8
        pops = 0
        while edges:
            if pops == cap:
                edges.sort(key=itemgetter(0))
                return _scan(edges, parent, size, total, need)
            w, u, v = heappop(edges)
            pops += 1
            if u == v:
                continue
            root_u = _find(parent, u)
            root_v = _find(parent, v)
            if root_u == root_v:
                continue
            if size[root_u] < size[root_v]:
                root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            size[root_u] += size[root_v]
            total += w
            need -= 1
            if need == 0:
                return total
        return -1

    # Keying on the weight alone avoids comparing endpoints whenever
    # weights tie, which the many-equal-weights graphs do constantly.
    edges.sort(key=itemgetter(0))
    return _scan(edges, parent, size, 0, need)


def _find(parent, x):
    """Root of ``x``, halving the path as we go."""
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def _scan(edges, parent, size, total, need):
    """Kruskal scan of weight-sorted ``edges``; MST total or -1.

    The root finds are inlined rather than factored out: this loop
    runs once per edge on the sparse tests, and two Python calls per
    edge cost more than the duplicated dozen lines.
    """
    for w, u, v in edges:
        if u == v:
            continue  # a loop never joins a spanning tree
        root_u = u
        while parent[root_u] != root_u:
            parent[root_u] = parent[parent[root_u]]
            root_u = parent[root_u]
        root_v = v
        while parent[root_v] != root_v:
            parent[root_v] = parent[parent[root_v]]
            root_v = parent[root_v]
        if root_u == root_v:
            continue  # already connected; this edge would close a cycle
        # Union by size keeps the trees shallow.
        if size[root_u] < size[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_v] = root_u
        size[root_u] += size[root_v]
        total += w
        need -= 1
        if need == 0:
            return total
    return -1


def main():
    # The grader mounts the case at /input and /output and also names
    # them in the environment; local grading (no container) hands over
    # plain directories through the same variables, so honour those
    # first and fall back to the mounted paths.
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as handle:
        data = handle.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
