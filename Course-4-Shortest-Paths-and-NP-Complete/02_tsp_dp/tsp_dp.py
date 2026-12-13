import math
from pathlib import Path
import sys


def read_points(path: Path) -> list[tuple[float, float]]:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    count = int(lines[0])
    pts: list[tuple[float, float]] = []
    for line in lines[1 : count + 1]:
        xs, ys = line.split()[:2]
        pts.append((float(xs), float(ys)))
    return pts


def min_cycle_length(pts: list[tuple[float, float]]) -> float:
    n = len(pts)
    if n < 2:
        return 0.0

    dist = [[0.0] * n for _ in range(n)]
    for i in range(n):
        x1, y1 = pts[i]
        for j in range(i + 1, n):
            x2, y2 = pts[j]
            d = math.hypot(x1 - x2, y1 - y2)
            dist[i][j] = d
            dist[j][i] = d

    k = n - 1
    all_visited = (1 << k) - 1
    inf = math.inf
    dp = [[inf] * k for _ in range(1 << k)]

    for city in range(k):
        dp[1 << city][city] = dist[0][city + 1]

    for mask in range(1, 1 << k):
        cur_bits = mask
        while cur_bits:
            bit = cur_bits & -cur_bits
            end = bit.bit_length() - 1
            prev = mask ^ bit
            if prev:
                best = dp[mask][end]
                rem_bits = prev
                while rem_bits:
                    p_bit = rem_bits & -rem_bits
                    src = p_bit.bit_length() - 1
                    cost = dp[prev][src] + dist[src + 1][end + 1]
                    if cost < best:
                        best = cost
                    rem_bits ^= p_bit
                dp[mask][end] = best
            cur_bits ^= bit

    ans = inf
    for city in range(k):
        tour = dp[all_visited][city] + dist[city + 1][0]
        if tour < ans:
            ans = tour

    return ans


def main() -> None:
    raw_path = sys.argv[1] if len(sys.argv) > 1 else input("TSP file: ").strip()
    pts = read_points(Path(raw_path))
    print(math.floor(min_cycle_length(pts)))


if __name__ == "__main__":
    main()