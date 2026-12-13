from pathlib import Path

TARGETS = (1, 2, 3, 4, 17, 117, 517, 997)


def load_weights(path: Path) -> list[int]:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    return [int(line) for line in lines[1:]]


def mwis_flags(weights: list[int]) -> list[bool]:
    n = len(weights)
    picked = [False] * n
    if n == 0:
        return picked

    dp = [0] * (n + 1)
    dp[1] = weights[0]
    for i in range(2, n + 1):
        dp[i] = max(dp[i - 1], dp[i - 2] + weights[i - 1])

    idx = n
    while idx >= 2:
        if dp[idx - 1] >= dp[idx - 2] + weights[idx - 1]:
            idx -= 1
        else:
            picked[idx - 1] = True
            idx -= 2
    if idx == 1:
        picked[0] = True

    return picked


def main() -> None:
    weights = load_weights(Path("mwis.txt"))
    picked = mwis_flags(weights)
    print("".join("1" if picked[v - 1] else "0" for v in TARGETS))


if __name__ == "__main__":
    main()