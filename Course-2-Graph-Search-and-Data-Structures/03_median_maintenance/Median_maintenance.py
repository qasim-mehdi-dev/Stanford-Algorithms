import heapq
from pathlib import Path


def median_sum_mod(path: Path, mod: int = 10_000) -> int:
    lower: list[int] = []  # negated values simulate a max-heap
    upper: list[int] = []  # min-heap for the upper half
    running_sum = 0

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            val = int(line)

            if not lower or val <= -lower[0]:
                heapq.heappush(lower, -val)
            else:
                heapq.heappush(upper, val)

            if len(lower) > len(upper) + 1:
                heapq.heappush(upper, -heapq.heappop(lower))
            elif len(upper) > len(lower):
                heapq.heappush(lower, -heapq.heappop(upper))

            running_sum += -lower[0]

    return running_sum % mod


def main() -> None:
    print(median_sum_mod(Path("median.txt")))


if __name__ == "__main__":
    main()