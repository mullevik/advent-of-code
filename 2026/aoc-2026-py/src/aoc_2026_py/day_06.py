from collections import defaultdict, deque


def p1(inp: str) -> str:

    g = parse(inp)
    return str(find_middle(g))


def p2(
    inp: str,
    anchor_map: tuple[tuple[int, int], ...] = ((47, 30), (29, 59), (56, 35)),
    target: int = 2026,
) -> str:

    g = parse(inp)

    stack = [i + 1 for i, a in enumerate(anchor_map)]
    g_p = {i + 1: a for i, a in enumerate(anchor_map)}

    while stack:
        print(f"{len(g_p)=}")
        curr_a = stack.pop()
        curr_p = g_p[curr_a]

        for adj in g[curr_a]:
            if adj in g_p:
                continue

            anchor_dst = {a: dst(adj, a, g) for a, _ in g_p.items()}

            for c in four_neighbors(curr_p):
                if all(manhattan(c, g_p[i]) == d for i, d in anchor_dst.items()):
                    if adj == target:
                        return f"{c[0]},{c[1]}"
                    g_p[adj] = c
                    stack.append(adj)

    raise ValueError("unsatisfiable")


def four_neighbors(p: tuple[int, int]) -> list[tuple[int, int]]:
    return [
        (p[0] + 1, p[1] + 0),
        (p[0] - 1, p[1] + 0),
        (p[0] + 0, p[1] + 1),
        (p[0] + 0, p[1] - 1),
    ]


def manhattan(a, b) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def dst(src: int, dst: int, g: dict[int, set[int]]) -> int:
    bfs_queue = deque([src])
    distances = {src: 0}

    while bfs_queue:
        curr = bfs_queue.popleft()
        if curr == dst:
            return distances[dst]

        for adj in g[curr]:
            if adj not in distances:
                distances[adj] = distances[curr] + 1
                bfs_queue.append(adj)
    raise ValueError(f"no path {src=} {dst=}")


def find_middle(g: dict[int, set[int]]) -> int:

    min_degree = min(len(adjs) for adjs in g.values())

    bfs_queue = deque([v for v, adjs in g.items() if len(adjs) == min_degree])
    distances = {v: 0 for v, adjs in g.items() if len(adjs) == min_degree}

    while bfs_queue:
        curr = bfs_queue.popleft()

        for adj in g[curr]:
            if adj not in distances:
                distances[adj] = distances[curr] + 1
                bfs_queue.append(adj)

    max_distance = max(d for d in distances.values())

    max_distance_vertices = [v for v, d in distances.items() if d == max_distance]
    return max_distance_vertices[0]


def parse(inp: str) -> dict[int, set[int]]:
    g = defaultdict(set)
    for line in inp.split("\n"):
        if not line:
            continue
        parts = line.split("-")
        left = int(parts[0])
        for adj in parts[1].split(","):
            right = int(adj)
            g[left].add(right)
            g[right].add(left)

    return g


# .......
# .....b.
# .......
# ..2M...
# ..a1...
# .......
# ......c

# ? -> b = 2
# ? -> c = 3
# ? -> M = 1
# * -> b = 2
# * -> c = 3
# * -> M = 1
# & -> b = 2
# & -> a = 5
