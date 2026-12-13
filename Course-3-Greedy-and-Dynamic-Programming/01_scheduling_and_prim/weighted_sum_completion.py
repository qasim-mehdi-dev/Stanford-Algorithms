from pathlib import Path


def load_jobs(path: Path) -> list[tuple[int, int]]:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    jobs: list[tuple[int, int]] = []
    for line in lines[1:]:
        w, l = map(int, line.split())
        jobs.append((w, l))
    return jobs


def weighted_completion_sum(jobs: list[tuple[int, int]]) -> int:
    ordered = sorted(jobs, key=lambda job: job[0] / job[1], reverse=True)
    elapsed = 0
    total = 0

    for weight, length in ordered:
        elapsed += length
        total += weight * elapsed

    return total


def main() -> None:
    jobs = load_jobs(Path("jobs.txt"))
    print(weighted_completion_sum(jobs))


if __name__ == "__main__":
    main()