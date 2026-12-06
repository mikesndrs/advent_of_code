import pytest

from aoc.aoc_2026.python.ex_03 import main_func


@pytest.mark.parametrize(
    "filename, version, expected",
    [
        ("aoc/aoc_2026/inputs/03_a_test.txt", 1, 1),
        ("aoc/aoc_2026/inputs/03_b_test.txt", 1, 2),
        ("aoc/aoc_2026/inputs/03_c_test.txt", 1, 5),
        ("aoc/aoc_2026/inputs/03_d_test.txt", 1, 30),
        ("aoc/aoc_2026/inputs/03.txt", 1, 384),
        ("aoc/aoc_2026/inputs/03_e_test.txt", 2, 1),
        ("aoc/aoc_2026/inputs/03.txt", 2, 1785),
    ],
)
def test_main_func(filename, version, expected):
    assert main_func(filename, version) == expected
