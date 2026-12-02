"""https://adventofcode.com/2026/day/01"""

from typing import Dict, List

TOP_N = 3


def handle_input(input_filename: str) -> List[int]:
    """Get list of ids"""
    with open(input_filename, "r") as f:
        id_list = []
        for line in f:
            id_list.append(int(line.strip()))
    return id_list


def main_func(input_filename: str, version: int) -> int:
    """Multiply ids of most or least common items"""
    id_list = handle_input(input_filename)
    count_dict: Dict[int, int] = {}
    for val in id_list:
        count_dict[val] = count_dict.get(val, 0) + 1
    sorted_dict = sorted(count_dict, key=lambda k: count_dict[k], reverse=True)
    if version == 1:
        relevant_items = sorted_dict[:TOP_N]
    else:
        relevant_items = sorted_dict[-TOP_N:]
    res = 1
    for x in relevant_items:
        res *= x
    return res


def main() -> None:
    """Main func"""
    # Part 1
    assert main_func("aoc/aoc_2026/inputs/01_test.txt", 1) == 186276
    assert main_func("aoc/aoc_2026/inputs/01.txt", 1) == 485695285
    # # Part 2
    assert main_func("aoc/aoc_2026/inputs/01_test.txt", 2) == 193050
    assert main_func("aoc/aoc_2026/inputs/01.txt", 2) == 104035328


if __name__ == "__main__":
    main()
