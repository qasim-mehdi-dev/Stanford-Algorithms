from pathlib import Path

INF = 1_000_000
TARGETS = (7, 37, 59, 82, 99, 115, 133, 165, 188, 197)


def read_weighted_graph(path: Path) -> dict[int, list[tuple[int, int]]]:
    adj: dict[int, list[tuple[int, int]]] = {}
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if not parts:
                continue
            src = int(parts[0])
            edges: list[tuple[int, int]] = []
            for token in parts[1:]:
                dst_s, w_s = token.split(",", 1)
                edges.append((int(dst_s), int(w_s)))
            adj[src] = edges
    return adj


def shortest_paths(adj: dict[int, list[tuple[int, int]]], start: int, n: int) -> dict[int, int]:
    dist = {node: INF for node in range(1, n + 1)}
    dist[start] = 0
    seen: set[int] = set()

    while len(seen) < n:
        curr = None
        best = INF
        for node in range(1, n + 1):
            if node not in seen and dist[node] < best:
                best = dist[node]
                curr = node

        if curr is None:
            break

        seen.add(curr)
        for nxt, weight in adj.get(curr, ()):
            if nxt not in seen:
                cand = dist[curr] + weight
                if cand < dist[nxt]:
                    dist[nxt] = cand

    return dist


def main() -> None:
    adj = read_weighted_graph(Path("dijkstra.txt"))
    dist = shortest_paths(adj, start=1, n=200)
    print(",".join(str(dist[v]) for v in TARGETS))


if __name__ == "__main__":
    main()