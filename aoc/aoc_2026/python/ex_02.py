"""https://adventofcode.com/2026/day/02"""


PATTERN = "roygbv"


def handle_input(input_filename: str) -> str:
    """Get program from input"""
    with open(input_filename, "r") as f:
        for line in f:
            program = line.strip()
    return program


def build_count_dict(program: str) -> dict[str, int]:
    """Build dict with counts per character for program"""
    count_dict = {}
    for char in program:
        count_dict[char] = count_dict.get(char, 0) + 1
    return count_dict


def main_func(input_filename: str, version: int) -> int:
    """Calculate total amount of steps when running through program"""
    program = handle_input(input_filename)
    res = 0
    cur_idx = 0
    if version == 1:
        for char in program:
            next_idx = (2 * PATTERN)[cur_idx + 1 :].index(char)
            res += next_idx + 1
            cur_idx = PATTERN.index(char)
    if version == 2:
        count_dict = build_count_dict(program)
        cur_idx = 0
        while count_dict:
            for char in reversed(
                (2 * PATTERN)[cur_idx + 1 : cur_idx + 1 + len(PATTERN)]
            ):
                if char in count_dict:
                    count_dict[char] -= 1
                    if count_dict[char] == 0:
                        del count_dict[char]
                    break
            next_idx = (2 * PATTERN)[cur_idx + 1 :].index(char)
            res += next_idx + 1
            cur_idx = PATTERN.index(char)
    return res


def main() -> None:
    """Main func"""
    # Part 1
    assert main_func("aoc/aoc_2026/inputs/02_a_test.txt", 1) == 16
    assert main_func("aoc/aoc_2026/inputs/02_b_test.txt", 1) == 11
    assert main_func("aoc/aoc_2026/inputs/02_c_test.txt", 1) == 30
    assert main_func("aoc/aoc_2026/inputs/02_d_test.txt", 1) == 35
    assert main_func("aoc/aoc_2026/inputs/02.txt", 1) == 3582
    # # Part 2
    assert main_func("aoc/aoc_2026/inputs/02_e_test.txt", 2) == 32
    assert main_func("aoc/aoc_2026/inputs/02_f_test.txt", 2) == 33
    assert main_func("aoc/aoc_2026/inputs/02_g_test.txt", 2) == 55
    assert main_func("aoc/aoc_2026/inputs/02_h_test.txt", 2) == 103
    assert main_func("aoc/aoc_2026/inputs/02.txt", 2) == 5695


if __name__ == "__main__":
    main()
