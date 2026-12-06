import pytest

from aoc.aoc_2026.python.ex_04 import main_func


@pytest.mark.parametrize(
    "filename, version, expected",
    [
        ("aoc/aoc_2026/inputs/04_a_test.txt", 1, 16),
        ("aoc/aoc_2026/inputs/04.txt", 1, 8135),
        ("aoc/aoc_2026/inputs/04_b_test.txt", 2, 16),
        ("aoc/aoc_2026/inputs/04.txt", 2, 1782),
    ],
)
def test_main_func(filename, version, expected):
    assert main_func(filename, version) == expected
