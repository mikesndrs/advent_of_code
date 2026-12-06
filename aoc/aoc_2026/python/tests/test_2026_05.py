import pytest

from aoc.aoc_2026.python.ex_05 import main_func


@pytest.mark.parametrize(
    "filename, version, expected",
    [
        ("aoc/aoc_2026/inputs/05_test.txt", 1, 4268),
        ("aoc/aoc_2026/inputs/05.txt", 1, 25836),
        ("aoc/aoc_2026/inputs/05_test.txt", 2, 35332647),
        ("aoc/aoc_2026/inputs/05.txt", 2, 38417765),
    ],
)
def test_main_func(filename, version, expected):
    assert main_func(filename, version) == expected
