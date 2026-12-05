from aoc_2026_py.day_05 import handle_press, p1, p2


def test_p1() -> None:
    assert p1("[9] [*9] [/2] [1->9] [oct] [bksp]") == "4268"

def test_p2() -> None:
    assert p2("[9] [*9] [/2] [1->9] [oct] [bksp]") == "35332647"


def test_handle_press() -> None:
    assert handle_press("[4]", 0) == 4
    assert handle_press("[4]", 2) == 24
    assert handle_press("[*4]", 2) == 8
    assert handle_press("[/4]", 2) == 0
    assert handle_press("[1->8]", 101) == 808
    assert handle_press("[oct]", 123) == 173
    assert handle_press("[bksp]", 26) == 2
