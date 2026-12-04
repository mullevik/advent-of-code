from collections.abc import Iterable
from itertools import product


def p1(inp: str) -> str:
    return str(sum(barcode_cost(line) for line in inp.split("\n") if line.strip()))


def p2(inp: str) -> str:
    return str(barcode_cost("".join(inp.split("\n"))))


def min_possible_barcode_cost(code: str) -> int:
    return min(barcode_cost(fixed_code) for fixed_code in explode_bardcode(code))


def barcode_cost(code: str) -> int:

    for i in range(1, len(code) + 1):
        pattern = code[:i]

        new_pattern = apply_pattern(pattern, code)
        if new_pattern is not None:
            return len(new_pattern)

    raise ValueError("Impossible to generate")


def apply_pattern(pattern: str, code: str) -> str | None:
    n_repetitions = (len(code) // len(pattern)) + 1
    for r in range(n_repetitions):
        remaining_code = code[r * len(pattern) :]

        for p_idx in range(len(pattern)):
            if p_idx >= len(remaining_code):
                return pattern

            p = pattern[p_idx]
            c = remaining_code[p_idx]

            if p != c:
                if p == "?":
                    pattern = pattern[:p_idx] + c + pattern[p_idx + 1 :]
                elif c == "?":
                    continue
                else:
                    return None

    return pattern


COLORS: str = "roygbv"


def explode_bardcode(code: str) -> Iterable[str]:
    n_vars = len([ch for ch in code if ch == "?"])
    for combination in product(*[COLORS for _ in range(n_vars)]):
        c_idx = 0
        new_string = ""

        for ch in code:
            if ch == "?":
                new_string += combination[c_idx]
                c_idx += 1
            else:
                new_string += ch

        yield new_string
