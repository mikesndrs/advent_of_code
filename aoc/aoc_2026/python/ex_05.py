"""https://adventofcode.com/2026/day/05"""

N_PRESSES = 3


def handle_input(input_filename: str) -> list[str]:
    """Get list of buttons from input"""
    with open(input_filename, "r") as f:
        for line in f:
            buttons = line.strip().replace("[", "").replace("]", "").split(" ")
    return buttons


def num(val: str) -> int:
    """Turn string into number"""
    if val == "":
        return 0
    else:
        return int(val)


def press_button(button: str, cur_value: int) -> int:
    """Press given button for current display value"""
    if button == "bksp":
        new_val = num(str(cur_value)[:-1])
    elif button == "oct":
        new_val = num(oct(cur_value)[2:])
    elif "->" in button:
        first, second = button.split("->")
        new_val = int(str(cur_value).replace(first, second))
    elif "/" in button:
        new_val = cur_value // int(button.strip("/"))
    elif "*" in button:
        new_val = cur_value * int(button.strip("*"))
    else:
        new_val = num(str(cur_value) + button)
    if new_val > 9999:
        return cur_value
    return new_val


def iter_buttons(version: int, buttons: list[str]) -> dict[int, int]:
    """Find set of display values that can be achieved with given set of buttons"""
    seen = {0: 0}
    todo_list = [(0, 0)]
    while todo_list:
        pressed_buttons, cur_value = todo_list.pop()
        if version == 1 and pressed_buttons == N_PRESSES:
            continue
        for button in buttons:
            new_value = press_button(button, cur_value)
            if new_value not in seen or (
                version == 1 and pressed_buttons + 1 < seen[new_value]
            ):
                todo_list.append((pressed_buttons + 1, new_value))
                seen[new_value] = pressed_buttons + 1
    return seen


def main_func(input_filename: str, version: int) -> int:
    """Find sum of all achievable display values"""
    buttons = handle_input(input_filename)
    my_set = iter_buttons(version, buttons)
    res = sum(my_set.keys())
    print(res)
    return res


def main() -> None:
    """Main func"""
    # Part 1
    assert main_func("aoc/aoc_2026/inputs/05_test.txt", 1) == 4268
    assert main_func("aoc/aoc_2026/inputs/05.txt", 1) == 25836
    # # Part 2
    assert main_func("aoc/aoc_2026/inputs/05_test.txt", 2) == 35332647
    assert main_func("aoc/aoc_2026/inputs/05.txt", 2) == 38417765


if __name__ == "__main__":
    main()
