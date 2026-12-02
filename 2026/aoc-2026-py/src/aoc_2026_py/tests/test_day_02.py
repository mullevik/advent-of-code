from aoc_2026_py.day_02 import p1, p2


def test_p1() -> None:
    assert p1("roygbv") == "11"
    assert p1("vbgyor") == "30"
    assert p1("vvvvvv") == "35"


def test_p2() -> None:
    assert p2("rybryb") == "32"
    assert p2("vrvbvg") == "33"
    assert p2("groovyyoyo") == "55"
    assert p2("roygbvroygbvroygbv") == "103"
