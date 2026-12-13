import heapq
from pathlib import Path


def read_undirected_graph(path: Path) -> tuple[int, dict[int, list[tuple[int, int]]]]:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    n_nodes = int(lines[0].split()[0])
    adj: dict[int, list[tuple[int, int]]] = {i: [] for i in range(1, n_nodes + 1)}

    for line in lines[1:]:
        u, v, cost = map(int, line.split())
        adj[u].append((v, cost))
        adj[v].append((u, cost))

    return n_nodes, adj


def prim_mst_cost(n_nodes: int, adj: dict[int, list[tuple[int, int]]], start: int = 1) -> int:
    seen = {start}
    heap = [(cost, v) for v, cost in adj[start]]
    heapq.heapify(heap)
    total = 0

    while heap and len(seen) < n_nodes:
        cost, u = heapq.heappop(heap)
        if u in seen:
            continue
        seen.add(u)
        total += cost

        for v, weight in adj[u]:
            if v not in seen:
                heapq.heappush(heap, (weight, v))

    return total


def main() -> None:
    n_nodes, adj = read_undirected_graph(Path("edges.txt"))
    print(prim_mst_cost(n_nodes, adj))


if __name__ == "__main__":
    main()