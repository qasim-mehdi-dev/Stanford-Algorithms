import heapq
from pathlib import Path


class TreeNode:
    def __init__(self, weight: int, left: "TreeNode | None" = None, right: "TreeNode | None" = None) -> None:
        self.weight = weight
        self.left = left
        self.right = right

    def __lt__(self, other: "TreeNode") -> bool:
        return self.weight < other.weight


def load_weights(path: Path) -> list[int]:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    return [int(line) for line in lines[1:]]


def codeword_lengths(weights: list[int]) -> list[int]:
    heap = [TreeNode(w) for w in weights]
    heapq.heapify(heap)

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, TreeNode(a.weight + b.weight, a, b))

    depths: list[int] = []
    stack: list[tuple[TreeNode | None, int]] = [(heap[0] if heap else None, 0)]

    while stack:
        node, depth = stack.pop()
        if node is None:
            continue
        if node.left is None and node.right is None:
            depths.append(depth)
        else:
            stack.append((node.right, depth + 1))
            stack.append((node.left, depth + 1))

    return depths


def main() -> None:
    weights = load_weights(Path("huffman.txt"))
    depths = codeword_lengths(weights)
    print(f"max={max(depths)} min={min(depths)}")


if __name__ == "__main__":
    main()