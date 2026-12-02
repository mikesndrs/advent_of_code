import pytest

from aoc.aoc_2026.python.ex_02 import main_func


@pytest.mark.parametrize(
    "filename, version, expected",
    [
        ("aoc/aoc_2026/inputs/02_a_test.txt", 1, 16),
        ("aoc/aoc_2026/inputs/02_b_test.txt", 1, 11),
        ("aoc/aoc_2026/inputs/02_c_test.txt", 1, 30),
        ("aoc/aoc_2026/inputs/02_d_test.txt", 1, 35),
        ("aoc/aoc_2026/inputs/02.txt", 1, 3582),
        ("aoc/aoc_2026/inputs/02_e_test.txt", 2, 32),
        ("aoc/aoc_2026/inputs/02_f_test.txt", 2, 33),
        ("aoc/aoc_2026/inputs/02_g_test.txt", 2, 55),
        ("aoc/aoc_2026/inputs/02_h_test.txt", 2, 103),
        ("aoc/aoc_2026/inputs/02.txt", 2, 5695),
    ],
)
def test_main_func(filename, version, expected):
    assert main_func(filename, version) == expected
