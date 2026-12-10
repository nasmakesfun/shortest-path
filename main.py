"""Fast exact shortest-path solver.

Reads one graph file and one batch of queries, writes one answer per
query: the smallest total weight from s to t, or -1 when t cannot be
reached from s. Weights are non-negative integers, so Dijkstra with a
binary heap gives exact answers, and Python integers keep them exact
no matter how large they grow.

One Dijkstra run serves every query that shares a source. Queries are
grouped by source, repeated (s, t) pairs are answered once, and each
run stops as soon as every target of that source has settled. A query
with s equal to t is answered 0 without any search.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        with open(out_path, "w") as f:
            f.write("")
        return
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency with parallel edges collapsed to the lightest one.
    # Self loops can never improve a distance (weights are >= 0 and
    # the distance from a node to itself is 0), so they are dropped.
    best = [dict() for _ in range(n)]
    pos = 3
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        if u == v:
            continue
        d = best[u]
        old = d.get(v)
        if old is None or w < old:
            d[v] = w
    adj = [list(d.items()) for d in best]

    answers = [-1] * q
    # source -> {target: [query indexes]}
    by_source = {}
    for i in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[i] = 0
            continue
        targets = by_source.get(s)
        if targets is None:
            targets = by_source[s] = {}
        idxs = targets.get(t)
        if idxs is None:
            targets[t] = [i]
        else:
            idxs.append(i)

    # One dist/stamp pair for all runs: a node's dist is valid only
    # when stamp[node] equals the current run id. This avoids
    # allocating a fresh [INF] * n list per source, which dominates
    # on graphs where few nodes are reachable (or none at all).
    dist = [INF] * n
    stamp = [0] * n
    run_id = 0
    for s, targets in by_source.items():
        run_id += 1
        remaining = len(targets)
        dist[s] = 0
        stamp[s] = run_id
        heap = [(0, s)]
        push = heappush
        pop = heappop
        adj_local = adj
        dist_local = dist
        stamp_local = stamp
        targets_get = targets.get
        while heap:
            d, u = pop(heap)
            if d != dist_local[u]:
                continue
            idxs = targets_get(u)
            if idxs is not None:
                for i in idxs:
                    answers[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj_local[u]:
                nd = d + w
                if stamp_local[v] != run_id or nd < dist_local[v]:
                    stamp_local[v] = run_id
                    dist_local[v] = nd
                    push(heap, (nd, v))

    with open(out_path, "w") as f:
        f.write("\n".join(str(a) for a in answers))
        if q:
            f.write("\n")


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        in_dir = "/input"
        names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
        case = names[0]
        in_path = os.path.join(in_dir, case)
        out_path = os.path.join("/output", case[:-3] + ".out")
        os.makedirs("/output", exist_ok=True)
    solve(in_path, out_path)


if __name__ == "__main__":
    main(sys.argv)
