from collections import defaultdict
from pathlib import Path


def load_graph(path: Path) -> tuple[dict[int, list[int]], dict[int, list[int]], int]:
    fwd: dict[int, list[int]] = defaultdict(list)
    rev: dict[int, list[int]] = defaultdict(list)
    max_id = 0

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if not parts:
                continue
            u, v = int(parts[0]), int(parts[1])
            fwd[u].append(v)
            rev[v].append(u)
            if u > max_id:
                max_id = u
            if v > max_id:
                max_id = v

    return fwd, rev, max_id


def reverse_postorder(rev: dict[int, list[int]], num_nodes: int) -> list[int]:
    seen: set[int] = set()
    order: list[int] = []

    for start in range(1, num_nodes + 1):
        if start in seen:
            continue
        seen.add(start)
        # Stack holds `(node, iterator_over_neighbors)` for iterative postorder.
        stack: list[tuple[int, object]] = [(start, iter(rev.get(start, ())))]

        while stack:
            node, nbrs = stack[-1]
            for nxt in nbrs:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, iter(rev.get(nxt, ()))))
                    break
            else:
                order.append(node)
                stack.pop()

    order.reverse()
    return order


def component_sizes(fwd: dict[int, list[int]], order: list[int]) -> list[int]:
    seen: set[int] = set()
    sizes: list[int] = []

    for root in order:
        if root in seen:
            continue
        seen.add(root)
        work = [root]
        count = 0

        while work:
            curr = work.pop()
            count += 1
            for nxt in fwd.get(curr, ()):
                if nxt not in seen:
                    seen.add(nxt)
                    work.append(nxt)

        sizes.append(count)

    sizes.sort(reverse=True)
    return sizes


def main() -> None:
    fwd, rev, max_id = load_graph(Path("SCC.txt"))
    order = reverse_postorder(rev, max_id)
    sizes = component_sizes(fwd, order)
    top5 = (sizes + [0] * 5)[:5]
    print(",".join(str(x) for x in top5))


if __name__ == "__main__":
    main()