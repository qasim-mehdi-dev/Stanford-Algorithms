import bisect
from collections import Counter
from pathlib import Path


def count_target_sums(path: Path, lo: int = -10_000, hi: int = 10_000) -> int:
    with path.open("r", encoding="utf-8") as f:
        nums = [int(line) for line in f if line.strip()]

    counts = Counter(nums)
    uniq = sorted(counts)
    targets: set[int] = set()

    for x in uniq:
        left = bisect.bisect_left(uniq, lo - x)
        right = bisect.bisect_right(uniq, hi - x)

        for idx in range(left, right):
            y = uniq[idx]
            if x != y or counts[x] > 1:
                targets.add(x + y)

    return len(targets)


def main() -> None:
    print(count_target_sums(Path("2_sum.txt")))


if __name__ == "__main__":
    main()