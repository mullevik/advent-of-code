from aoc_2026_py.day_04 import (
    barcode_cost,
    explode_bardcode,
    min_possible_barcode_cost,
    p1,
)


def test_p1() -> None:
    assert (
        p1("""rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""")
        == "16"
    )


def test_barcode_cost() -> None:

    assert barcode_cost("rgbrgbrgbr") == 3


def test_min_possible_barcode_cost() -> None:

    assert min_possible_barcode_cost("rgbrgbrgbr") == 3
    assert min_possible_barcode_cost("?rv") == 2
    assert min_possible_barcode_cost("o??v???y") == 5
    assert min_possible_barcode_cost("o??v???y") == 5
    assert min_possible_barcode_cost("??bg?v??") == 4
    assert min_possible_barcode_cost("??b?????") == 1
    assert min_possible_barcode_cost("???") == 1


def test_explode_barcode() -> None:

    assert list(explode_bardcode("rgbrgbrgbr")) == ["rgbrgbrgbr"]
    assert list(explode_bardcode("?rv")) == ["rrv", "orv", "yrv", "grv", "brv", "vrv"]
    assert len(list(explode_bardcode("r?v?"))) == 6**2
