import heapq
import math
from pathlib import Path


def read_edges(path: Path) -> tuple[int, list[tuple[int, int, int]]]:
    edges: list[tuple[int, int, int]] = []
    with path.open("r", encoding="utf-8") as f:
        header = f.readline().split()
        n = int(header[0])
        for line in f:
            parts = line.split()
            if len(parts) >= 3:
                edges.append((int(parts[0]), int(parts[1]), int(parts[2])))
    return n, edges


def potentials(n: int, edges: list[tuple[int, int, int]]) -> list[int] | None:
    pot = [0] * (n + 1)

    for _ in range(n):
        changed = False
        for u, v, w in edges:
            cand = pot[u] + w
            if cand < pot[v]:
                pot[v] = cand
                changed = True
        if not changed:
            break

    for u, v, w in edges:
        if pot[u] + w < pot[v]:
            return None

    return pot[1:]


def min_dist_from_source(
    n: int,
    adj: list[list[tuple[int, int]]],
    src: int,
    pot: list[int],
) -> float:
    inf = math.inf
    d_re = [inf] * n
    d_re[src] = 0
    pq = [(0, src)]

    while pq:
        d_u, u = heapq.heappop(pq)
        if d_u > d_re[u]:
            continue
        for v, w_re in adj[u]:
            nd = d_u + w_re
            if nd < d_re[v]:
                d_re[v] = nd
                heapq.heappush(pq, (nd, v))

    best = inf
    p_src = pot[src]
    for v in range(n):
        if d_re[v] < inf:
            actual = d_re[v] - p_src + pot[v]
            if actual < best:
                best = actual
    return best


def shortest_pair_min(path: Path) -> float | None:
    n, edges = read_edges(path)
    pot = potentials(n, edges)
    if pot is None:
        return None

    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        ui, vi = u - 1, v - 1
        adj[ui].append((vi, w + pot[ui] - pot[vi]))

    ans = math.inf
    for src in range(n):
        m = min_dist_from_source(n, adj, src, pot)
        if m < ans:
            ans = m
    return ans


def main() -> None:
    targets = [Path("g1.txt"), Path("g2.txt"), Path("g3.txt")]
    mins: list[float] = []

    for p in targets:
        if not p.exists():
            print(f"{p}: missing")
            continue
        val = shortest_pair_min(p)
        if val is None:
            print(f"{p}: negative cycle")
        else:
            print(f"{p}: {val}")
            mins.append(val)

    print("NULL" if not mins else min(mins))


if __name__ == "__main__":
    main()