import re
import sys
from pathlib import Path
from typing import Counter

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.utils import *

FILE = "input/day05.txt"


def main():
    pt1()
    pt2()


def pt1():
    # Test
    test_input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
    test_input = parse(read_test(test_input))
    test(task1(test_input), 4268)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 1 solution: {task1(input)}")


def pt2():
    # Test
    test_input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
    test_input = parse(read_test(test_input))
    test(task2(test_input), 35332647)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 2 solution: {task2(input)}")


#########################################################


def parse(input):
    regex = r"(?<=\[)[^\]]+(?=\])"
    return next(re.findall(regex, line) for line in input)

def apply_command(screen_num, command:str):
    if command == "bksp":
        if screen_num == "0":
            return screen_num
        if len(screen_num) == 1:
            return "0"
        return screen_num[:-1]
    elif command == "oct":
        return oct(int(screen_num))[2:]
    elif command.startswith("/"):
        return str(int(screen_num) // int(command[1:]))
    elif command.startswith("*"):
        return str(int(screen_num) * int(command[1:]))
    elif "->" in command:
        old, new = command.split("->")
        return screen_num.replace(old, new)
    else:
        if screen_num == "0":
            return command
        return screen_num + command

def task1(buttons):
    unique_nums = set()
    def helper(screen_num, buttons, depth=0):
        if depth == 3:
            return screen_num
        for button in buttons:
            new_screen_num = apply_command(screen_num, button)
            result = helper(new_screen_num, buttons, depth + 1)
            if result is not None:
                unique_nums.add(result)
    helper("0", buttons)
    return sum(int(num) for num in unique_nums)

def task2(buttons):
    unique_nums = set()
    new_nums_queue = ["0"]
    while new_nums_queue:
        screen_num = new_nums_queue.pop(0)
        for button in buttons:
            new_screen_num = apply_command(screen_num, button)
            if len(new_screen_num) >= 5:
                continue
            if new_screen_num in unique_nums:
                continue
            unique_nums.add(new_screen_num)
            new_nums_queue.append(new_screen_num)
    return sum(int(num) for num in unique_nums)


if __name__ == "__main__":
    benchmark(main)
    # main()
