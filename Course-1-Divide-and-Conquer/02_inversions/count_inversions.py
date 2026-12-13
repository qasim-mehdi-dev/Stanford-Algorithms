from pathlib import Path


def sort_and_count(nums: list[int]) -> tuple[list[int], int]:
    n = len(nums)
    if n < 2:
        return nums, 0

    mid = n // 2
    left, left_inv = sort_and_count(nums[:mid])
    right, right_inv = sort_and_count(nums[mid:])
    merged, split_inv = merge(left, right)

    return merged, left_inv + right_inv + split_inv


def merge(left: list[int], right: list[int]) -> tuple[list[int], int]:
    out = []
    inversions = 0
    i = j = 0
    len_left, len_right = len(left), len(right)

    while i < len_left and j < len_right:
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            # Every remaining element in `left` is greater than `right[j]`.
            inversions += len_left - i
            j += 1

    if i < len_left:
        out.extend(left[i:])
    if j < len_right:
        out.extend(right[j:])

    return out, inversions


def load_integers(path: Path) -> list[int]:
    with path.open("r", encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]


def main() -> None:
    path = Path("IntegerArray.txt")
    if not path.exists():
        raise SystemExit(f"Missing input file: {path}")

    nums = load_integers(path)
    _, total = sort_and_count(nums)
    print(total)


if __name__ == "__main__":
    main()