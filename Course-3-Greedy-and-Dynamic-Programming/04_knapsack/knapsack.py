from pathlib import Path
import sys


def load_items(path: Path) -> tuple[int, list[tuple[int, int]]]:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        return 0, []

    capacity, count = map(int, lines[0].split())
    items: list[tuple[int, int]] = []
    for line in lines[1 : count + 1]:
        val, wt = map(int, line.split())
        items.append((val, wt))

    return capacity, items


def max_knapsack_value(capacity: int, items: list[tuple[int, int]]) -> int:
    n = len(items)
    cache: dict[tuple[int, int], int] = {}

    def solve(idx: int, rem_cap: int) -> int:
        if idx == n or rem_cap <= 0:
            return 0
        key = (idx, rem_cap)
        if key in cache:
            return cache[key]

        val, wt = items[idx]
        best = solve(idx + 1, rem_cap)
        if wt <= rem_cap:
            take = val + solve(idx + 1, rem_cap - wt)
            if take > best:
                best = take

        cache[key] = best
        return best

    # Large item counts can exceed Python's default recursion depth.
    sys.setrecursionlimit(max(sys.getrecursionlimit(), n + 500))
    return solve(0, capacity)


def main() -> None:
    capacity, items = load_items(Path("knapsack_big.txt"))
    print(max_knapsack_value(capacity, items))


if __name__ == "__main__":
    main()