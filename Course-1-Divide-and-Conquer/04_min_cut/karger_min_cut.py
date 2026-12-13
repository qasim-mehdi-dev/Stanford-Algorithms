from pathlib import Path
import random


def read_graph(path: Path) -> tuple[list[int], list[tuple[int, int]]]:
    nodes: set[int] = set()
    edges: list[tuple[int, int]] = []

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            vals = [int(x) for x in line.split()]
            u = vals[0]
            nodes.add(u)
            for v in vals[1:]:
                nodes.add(v)
                if u < v:
                    edges.append((u, v))

    return sorted(nodes), edges


def single_cut_trial(nodes: list[int], edges: list[tuple[int, int]], rng: random.Random) -> int:
    parent = {node: node for node in nodes}

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    remaining = len(nodes)
    order = edges.copy()
    rng.shuffle(order)

    for u, v in order:
        if remaining <= 2:
            break
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            remaining -= 1

    return sum(1 for u, v in edges if find(u) != find(v))


def main() -> None:
    nodes, edges = read_graph(Path("kargerMinCut.txt"))
    rng = random.Random()
    runs = 3000
    best = float("inf")

    for _ in range(runs):
        cut = single_cut_trial(nodes, edges, rng)
        if cut < best:
            best = cut
            print(f"best={best}")

    print(best)


if __name__ == "__main__":
    main()