import pytest

from aoc.aoc_2026.python.ex_01 import main_func


@pytest.mark.parametrize(
    "filename, version, expected",
    [
        ("aoc/aoc_2026/inputs/01_test.txt", 1, 186276),
        ("aoc/aoc_2026/inputs/01.txt", 1, 485695285),
        ("aoc/aoc_2026/inputs/01_test.txt", 2, 193050),
        ("aoc/aoc_2026/inputs/01.txt", 2, 104035328),
    ],
)
def test_main_func(filename, version, expected):
    assert main_func(filename, version) == expected
