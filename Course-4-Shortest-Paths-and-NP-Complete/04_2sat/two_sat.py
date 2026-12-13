from pathlib import Path


def parse_2sat(filepath: Path) -> tuple[int, list[tuple[int, int]]]:
    clauses: list[tuple[int, int]] = []
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    n = int(lines[0])
    for line in lines[1:]:
        a, b = map(int, line.split())
        clauses.append((a, b))
    return n, clauses


def lit_to_idx(lit: int, n: int) -> int:
    # +1 .. +n   -> 0 .. n - 1
    # -1 .. -n   -> n .. 2n - 1
    return (lit - 1) if lit > 0 else (n + (-lit) - 1)


def is_satisfiable_2sat(n: int, clauses: list[tuple[int, int]]) -> bool:
    num_nodes = 2 * n
    adj: list[list[int]] = [[] for _ in range(num_nodes)]
    rev_adj: list[list[int]] = [[] for _ in range(num_nodes)]

    def add_edge(u: int, v: int) -> None:
        adj[u].append(v)
        rev_adj[v].append(u)

    for a, b in clauses:
        # (a OR b) <=> (~a -> b) AND (~b -> a)
        u_a = lit_to_idx(a, n)
        u_b = lit_to_idx(b, n)
        not_a = lit_to_idx(-a, n)
        not_b = lit_to_idx(-b, n)

        add_edge(not_a, u_b)
        add_edge(not_b, u_a)

    # Pass 1: iterative DFS on reversed graph for finishing order
    visited = [False] * num_nodes
    order: list[int] = []

    for start in range(num_nodes):
        if visited[start]:
            continue
        visited[start] = True
        stack: list[tuple[int, int]] = [(start, 0)]
        while stack:
            node, idx = stack[-1]
            neighbors = rev_adj[node]
            if idx < len(neighbors):
                stack[-1] = (node, idx + 1)
                nxt = neighbors[idx]
                if not visited[nxt]:
                    visited[nxt] = True
                    stack.append((nxt, 0))
            else:
                order.append(node)
                stack.pop()

    # Pass 2: iterative DFS on original graph in reverse finishing order
    comp_id = [-1] * num_nodes
    current_comp = 0

    for start in reversed(order):
        if comp_id[start] != -1:
            continue
        comp_id[start] = current_comp
        stack_simple = [start]
        while stack_simple:
            node = stack_simple.pop()
            for nxt in adj[node]:
                if comp_id[nxt] == -1:
                    comp_id[nxt] = current_comp
                    stack_simple.append(nxt)
        current_comp += 1

    # Unsatisfiable if any variable x and -x belong to the same SCC
    for var in range(1, n + 1):
        if comp_id[lit_to_idx(var, n)] == comp_id[lit_to_idx(-var, n)]:
            return False

    return True


def resolve_data_file(filename: str) -> Path:
    cwd_path = Path(filename)
    if cwd_path.exists():
        return cwd_path
    script_dir_path = Path(__file__).resolve().parent / filename
    return script_dir_path


def solve_all(filenames: list[str]) -> str:
    bits: list[str] = []
    for name in filenames:
        path = resolve_data_file(name)
        n, clauses = parse_2sat(path)
        sat = is_satisfiable_2sat(n, clauses)
        bits.append("1" if sat else "0")
    return "".join(bits)


if __name__ == "__main__":
    files = [f"2sat{i}.txt" for i in range(1, 7)]
    print(solve_all(files))