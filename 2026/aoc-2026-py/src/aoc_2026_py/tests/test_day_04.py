from aoc_2026_py.day_04 import (
    apply_pattern,
    barcode_cost,
    explode_bardcode,
    p1,
    p2,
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


def test_p2() -> None:
    assert (
        p2("""rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""")
        == "16"
    )


def test_barcode_cost() -> None:

    assert barcode_cost("rgbrgbrgbr") == 3


def test_apply_pattern() -> None:
    assert apply_pattern("re", "rererer") == "re"
    assert apply_pattern("r?", "rererer") == "re"
    assert apply_pattern("r?", "r?rerer") == "re"
    assert apply_pattern("re", "rerxrer") is None


def test_min_possible_barcode_cost() -> None:

    assert barcode_cost("rgbrgbrgbr") == 3
    assert barcode_cost("?rv") == 2
    assert barcode_cost("o??v???y") == 5
    assert barcode_cost("o??v???y") == 5
    assert barcode_cost("??bg?v??") == 4
    assert barcode_cost("??b?????") == 1
    assert barcode_cost("???") == 1


def test_explode_barcode() -> None:

    assert list(explode_bardcode("rgbrgbrgbr")) == ["rgbrgbrgbr"]
    assert list(explode_bardcode("?rv")) == ["rrv", "orv", "yrv", "grv", "brv", "vrv"]
    assert len(list(explode_bardcode("r?v?"))) == 6**2
