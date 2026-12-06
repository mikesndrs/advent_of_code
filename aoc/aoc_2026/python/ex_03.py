"""https://adventofcode.com/2026/day/03"""

POS = tuple[int, int]
GRID = set[POS]
POS_LIST = tuple[POS, POS, POS, POS]


def handle_input(input_filename: str) -> GRID:
    """Get set with positions of trees in grid"""
    grid = set()
    with open(input_filename, "r") as f:
        for y, line in enumerate(f.readlines()):
            for x, char in enumerate(line.strip()):
                if char == "#":
                    grid.add((x, y))
    return grid


def check_grid(grid: GRID, pos_list: POS_LIST) -> bool:
    """Check if all positions are in grid"""
    return len(set(pos_list) & grid) == len(pos_list)


def get_n(grid: GRID) -> int:
    """Get highest position value in grid"""
    return max([max(x, y) for x, y in grid]) + 1


def main_func(input_filename: str, version: int) -> int:
    """Find number of squares present in grid"""
    grid = handle_input(input_filename)
    res = 0

    n = get_n(grid)
    for i, j in grid:
        for k_hor in range(1, min([n - i, n - j])):
            if version == 1:
                my_range = [0]
            else:
                my_range = range(0, max([n - i - k_hor, n - j - k_hor]))
            for k_ver in my_range:
                pos_list = (
                    (i, j),
                    (i + k_hor, j + k_ver),
                    (i + k_hor - k_ver, j + k_hor + k_ver),
                    (i - k_ver, j + k_hor),
                )
                if check_grid(grid, pos_list):
                    res += 1

    print(res)
    return res


def main() -> None:
    """Main func"""
    # Part 1
    assert main_func("aoc/aoc_2026/inputs/03_a_test.txt", 1) == 1
    assert main_func("aoc/aoc_2026/inputs/03_b_test.txt", 1) == 2
    assert main_func("aoc/aoc_2026/inputs/03_c_test.txt", 1) == 5
    assert main_func("aoc/aoc_2026/inputs/03_d_test.txt", 1) == 30
    assert main_func("aoc/aoc_2026/inputs/03.txt", 1) == 384
    # # Part 2
    assert main_func("aoc/aoc_2026/inputs/03_e_test.txt", 2) == 1
    assert main_func("aoc/aoc_2026/inputs/03.txt", 2) == 1785


if __name__ == "__main__":
    main()
