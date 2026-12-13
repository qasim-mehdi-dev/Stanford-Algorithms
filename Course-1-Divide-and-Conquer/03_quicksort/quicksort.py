from pathlib import Path


def pick_median_pivot(arr: list[int], left: int, right: int) -> int:
    mid = left + (right - left) // 2
    a, b, c = arr[left], arr[mid], arr[right]

    if (a > b) != (a > c):
        return left
    if (b > a) != (b > c):
        return mid
    return right


def partition_around_pivot(arr: list[int], left: int, right: int, pivot_idx: int) -> int:
    # Move chosen pivot to the front so standard Lomuto-style scan can run in-place.
    arr[left], arr[pivot_idx] = arr[pivot_idx], arr[left]
    pivot = arr[left]

    boundary = left + 1
    for idx in range(left + 1, right + 1):
        if arr[idx] < pivot:
            arr[idx], arr[boundary] = arr[boundary], arr[idx]
            boundary += 1

    pivot_final = boundary - 1
    arr[left], arr[pivot_final] = arr[pivot_final], arr[left]
    return pivot_final


def count_comparisons(arr: list[int], left: int, right: int) -> int:
    if left >= right:
        return 0

    comparisons = right - left
    pivot_idx = pick_median_pivot(arr, left, right)
    split = partition_around_pivot(arr, left, right, pivot_idx)

    return (
        comparisons
        + count_comparisons(arr, left, split - 1)
        + count_comparisons(arr, split + 1, right)
    )


def main() -> None:
    path = Path("Quicksort.txt")
    with path.open("r", encoding="utf-8") as f:
        nums = [int(line) for line in f if line.strip()]

    print(count_comparisons(nums, 0, len(nums) - 1))


if __name__ == "__main__":
    main()