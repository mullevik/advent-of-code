COLORS: str = "roygbv"
COLORS_TWICE: str = COLORS + COLORS


def p1(inp: str) -> str:
    total_dst = 0
    curr_idx = 0
    for ch in inp:
        next_idx = COLORS_TWICE[curr_idx + 1 :].find(ch)
        total_dst += (next_idx + curr_idx) - curr_idx + 1
        curr_idx = COLORS.find(ch)

    return str(total_dst)


def p2(inp: str) -> str:
    sorted_inp = "".join(
        sorted(inp, key=lambda ch: COLORS_TWICE[1:].find(ch), reverse=True)
    )
    return p1(sorted_inp)
