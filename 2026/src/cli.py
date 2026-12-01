import argparse

import day_01


def cli() -> None:

    parser = argparse.ArgumentParser()
    parser.add_argument("input")

    args = parser.parse_args()

    with open(args.input) as fp:
        inp = fp.read()

    print(f"p1: {day_01.p1(inp)}")
    print(f"p2: {day_01.p2(inp)}")


if __name__ == "__main__":
    cli()
