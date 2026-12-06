from aoc_2026_py.day_06 import p1, p2


def test_p1() -> None:
    assert (
        p1("""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""")
        == "6"
    )


def test_p2() -> None:
    assert (
        p2(
            """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""",
            mapping=((11, 20), (10, 22), (12, 20)),
            target=7,
        )
        == "unexpected"
    )
