"""https://adventofcode.com/2026/day/04"""

from typing import List

colors = ["r", "o", "y", "g", "b", "v"]


def handle_input(input_filename: str, version: int) -> List[str]:
    """Get list of barcodes"""
    with open(input_filename, "r") as f:
        string_list = f.read().strip().split("\n")
        if version == 1:
            return string_list
        else:
            return ["".join(string_list)]


def check_compatible(idx_dict: dict[str, list[int]], i: int) -> bool:
    """Check if modulus i is compatible with the current barcode"""
    seen = set()
    for key in idx_dict.keys():
        vals = set(x % i for x in idx_dict[key])
        if seen & vals:
            return False
        seen = seen | vals
    return True


def main_func(input_filename: str, version: int) -> int:
    """Get sum of modulus values for all barcodes in list"""
    lines = handle_input(input_filename, version)
    res = 0
    for line in lines:
        idx_dict: dict[str, list[int]] = {}
        for idx, char in enumerate(line):
            if char == "?":
                continue
            idx_dict[char] = idx_dict.get(char, []) + [idx]
        for i in range(1, len(line) + 1):
            if check_compatible(idx_dict, i):
                res += i
                break
    print(res)
    return res


def main() -> None:
    """Main func"""
    # Part 1
    assert main_func("aoc/aoc_2026/inputs/04_a_test.txt", 1) == 16
    assert main_func("aoc/aoc_2026/inputs/04.txt", 1) == 8135
    # Part 2
    assert main_func("aoc/aoc_2026/inputs/04_b_test.txt", 2) == 16
    assert main_func("aoc/aoc_2026/inputs/04.txt", 2) == 1782


if __name__ == "__main__":
    main()
