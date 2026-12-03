def p1(inp: str) -> str:
    m = parse(inp)

    y_max = max(p[1] for p in m)
    x_max = max(p[0] for p in m)

    n_squares = 0
    for p in m:
        opposite = p
        while opposite[0] <= x_max and opposite[1] <= y_max:
            opposite = (opposite[0] + 1, opposite[1] + 1)
            lower_left = (p[0], opposite[1])
            upper_right = (opposite[0], p[1])

            if opposite in m and lower_left in m and upper_right in m:
                n_squares += 1

    return str(n_squares)


def p2(inp: str) -> str:
    m = parse(inp)

    y_max = max(p[1] for p in m)
    x_max = max(p[0] for p in m)

    squares = set()

    for p_anchor in m:
        for p_dir in m:
            if p_anchor == p_dir:
                continue

            v = (p_dir[0] - p_anchor[0], p_dir[1] - p_anchor[1])
            v_r90 = (v[1], -v[0])

            a = (p_anchor[0] + v_r90[0], p_anchor[1] + v_r90[1])
            b = (a[0] + v[0], a[1] + v[1])

            if p_anchor in m and p_dir in m and a in m and b in m:
                sorted_s = tuple(sorted([p_anchor, p_dir, a, b]))
                squares.add(sorted_s)

    return str(len(squares))


def parse(inp: str) -> set[tuple[int, int]]:
    m = set()
    for y, row in enumerate(inp.split("\n")):
        for x, ch in enumerate(row):
            if ch == "#":
                m.add((x, y))

    return m
