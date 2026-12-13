from pathlib import Path


class DSU:
    def __init__(self, size: int) -> None:
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1
        self.components -= 1


def bit_masks(num_bits: int) -> list[int]:
    masks = [1 << i for i in range(num_bits)]
    masks.extend((1 << i) | (1 << j) for i in range(num_bits) for j in range(i + 1, num_bits))
    return masks


def count_clusters(path: Path) -> int:
    with path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    num_bits = int(lines[0].split()[1])
    index_by_val: dict[int, int] = {}
    vals: list[int] = []

    for line in lines[1:]:
        val = int("".join(line.split()), 2)
        if val not in index_by_val:
            index_by_val[val] = len(vals)
            vals.append(val)

    dsu = DSU(len(vals))
    masks = bit_masks(num_bits)

    for idx, val in enumerate(vals):
        for mask in masks:
            nbr = index_by_val.get(val ^ mask)
            if nbr is not None:
                dsu.union(idx, nbr)

    return dsu.components


def main() -> None:
    print(count_clusters(Path("clustering_big.txt")))


if __name__ == "__main__":
    main()