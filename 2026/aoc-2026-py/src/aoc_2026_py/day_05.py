import re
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
