from collections import defaultdict, deque


def p1(inp: str) -> str:

    g = parse(inp)
    return str(find_middle(g))


def p2(
    inp: str,
    mapping: tuple[tuple[int, int], ...] = ((47, 30), (29, 59), (56, 35)),
    target: int = 2026,
) -> str:

    g = parse(inp)
    m = find_middle(g)

    for v, adj in g.items():
        if v in (1, 2, 3):
            d = dst(v, m, g)
            to_2026 = dst(v, 2026, g)
            print(f"{v=}=>{adj=} {d=} {to_2026=}")

    TARGET = {3: 14, 2: 37, 1: 10}

    candidates = set()
    for x in range(200):
        for y in range(200):
            distances = {anchor: manhattan((y, x), anchor) for anchor in mapping}
            if set(distances.values()) == set(TARGET.values()):
                print(f"{y},{x} {distances=}")
                candidates.add((y, x))

    raise ValueError(
        f"I don't know how to solve this but only {len(candidates)} points can be this far from {target=} :shrug: so I tried to submit them all"
    )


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
