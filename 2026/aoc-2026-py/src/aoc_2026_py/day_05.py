import re
from collections import deque
from itertools import product


def p1(inp: str) -> str:

    presses = inp.split()

    unique_states = set()

    for sequence in product(presses + [None], presses + [None], presses + [None]):
        state = 0
        for p in sequence:
            if p is not None:
                state = handle_press(p, state)

        print(f"{state=} by {sequence=}")
        unique_states.add(state)

    return str(sum(unique_states))


def p2(inp: str) -> str:
    presses = inp.split()

    state_stack = [0]
    visited = {0}

    while state_stack:
        print(f"{len(visited)=}")
        curr = state_stack.pop()
        for p in presses:
            next = handle_press(p, curr)
            if len(str(next)) <= 4 and next not in visited:
                state_stack.append(next)
                visited.add(next)

    return str(sum(visited))


def handle_press(press: str, state: int) -> int:

    if (m := re.match(r"\[(\d)\]", press)) is not None:
        if state == 0:
            return int(m.group(1))
        else:
            return int(str(state) + m.group(1))

    elif (m := re.match(r"\[\*(\d)]", press)) is not None:
        return state * int(m.group(1))

    elif (m := re.match(r"\[\/(\d)]", press)) is not None:
        return state // int(m.group(1))
    elif (m := re.match(r"\[(\d)\-\>(\d)]", press)) is not None:
        return int(str(state).replace(m.group(1), m.group(2)))
    elif (m := re.match(r"\[oct]", press)) is not None:
        return int(oct(state)[2:])
    elif (m := re.match(r"\[bksp]", press)) is not None:
        _s = str(state)[:-1]
        if not _s:
            return 0
        return int(_s)

    else:
        raise ValueError(f"Invalid {press=}")
