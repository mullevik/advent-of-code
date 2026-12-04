from collections.abc import Iterable
from itertools import product


def p1(inp: str) -> str:

    return str(
        sum(min_possible_barcode_cost(line) for line in inp.split("\n") if line.strip())
    )


def min_possible_barcode_cost(code: str) -> int:
    return min(barcode_cost(fixed_code) for fixed_code in explode_bardcode(code))


def barcode_cost(code: str) -> int:

    for i in range(1, len(code) + 1):
        part = code[:i]

        generated = part * ((len(code) // len(part)) + 1)

        # print(f"{code=} {part=} {generated=}")
        if generated.startswith(code):
            return len(part)

    raise ValueError("Impossible to generate")


COLORS: str = "roygbv"


def explode_bardcode(code: str) -> Iterable[str]:
    n_vars = len([ch for ch in code if ch == "?"])
    print(f"gen {len(COLORS) ** n_vars} items")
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
