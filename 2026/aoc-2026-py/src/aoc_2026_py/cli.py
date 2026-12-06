import argparse

from aoc_2026_py import day_01, day_02, day_03, day_04, day_05, day_06

DAY_MAP = {
    1: day_01,
    2: day_02,
    3: day_03,
    4: day_04,
    5: day_05,
    6: day_06,
}


def cli() -> None:

    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=int)
    parser.add_argument("input")

    args = parser.parse_args()

    module = DAY_MAP[args.day]

    with open(args.input) as fp:
        inp = fp.read()

    print(f"day {args.day} p1: {getattr(module, 'p1')(inp)}")
    print(f"day {args.day} p2: {getattr(module, 'p2')(inp)}")


if __name__ == "__main__":
    cli()
