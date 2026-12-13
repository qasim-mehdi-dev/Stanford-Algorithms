import math
from pathlib import Path


def read_points(path: Path) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    with path.open("r", encoding="utf-8") as f:
        header = f.readline().strip()
        if not header:
            return pts
        count = int(header.split()[0])
        for _ in range(count):
            line = f.readline()
            if not line:
                break
            parts = line.split()
            if len(parts) >= 3:
                pts.append((float(parts[1]), float(parts[2])))
            else:
                pts.append((float(parts[0]), float(parts[1])))
    return pts


def greedy_tour_length(pts: list[tuple[float, float]]) -> int:
    n = len(pts)
    if n < 2:
        return 0

    seen = [False] * n
    cur = 0
    seen[cur] = True
    dist_sum = 0.0

    for _ in range(n - 1):
        x0, y0 = pts[cur]
        nxt = -1
        best_d2 = math.inf

        for i in range(n):
            if seen[i]:
                continue
            dx = x0 - pts[i][0]
            dy = y0 - pts[i][1]
            d2 = dx * dx + dy * dy
            if d2 < best_d2:
                best_d2 = d2
                nxt = i

        dist_sum += math.sqrt(best_d2)
        seen[nxt] = True
        cur = nxt

    dist_sum += math.hypot(pts[cur][0] - pts[0][0], pts[cur][1] - pts[0][1])
    return math.floor(dist_sum)


def main() -> None:
    pts = read_points(Path("nn.txt"))
    print(greedy_tour_length(pts))


if __name__ == "__main__":
    main()