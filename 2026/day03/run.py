import sys
from pathlib import Path
from typing import Counter

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.utils import *

FILE = "input/day03.txt"


def main():
    pt1()
    pt2()


def pt1():
    # Test
    test_input = """#.#.#
.....
#.#.#
.....
#.#.#"""
    test_input = parse(read_test(test_input))
    test(task1(test_input), 5)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 1 solution: {task1(input)}")


def pt2():
    # Test
    test_input = """#.#.#
.....
#.#.#
.....
#.#.#"""
    test_input = parse(read_test(test_input))
    test(task2(test_input), 6)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 2 solution: {task2(input)}")


#########################################################


def parse(input):
    data = dict()
    for y, line in enumerate(input):
        for x, c in enumerate(line):
            if c == "#":
                data[(x, y)] = 0
    return data


def task1(input):
    res = 0
    for a in input.keys():
        for b in input.keys():
            if a == b:
                continue
            other_1 = (a[0], b[1])
            other_2 = (b[0], a[1])
            is_square = (a[0] - b[0]) ** 2 == (a[1] - b[1]) ** 2
            if is_square and other_1 in input and other_2 in input:
                res += 1
    return res // 4



def task2(input):
    res = 0
    for ai,a in enumerate(input.keys()):
        for b in [x for x in input.keys()][ai+1:]:
            if a == b:
                continue
            diff_vector = (b[0] - a[0], b[1] - a[1])

            other_1 = (a[0] - diff_vector[1], a[1] + diff_vector[0])
            other_2 = (b[0] - diff_vector[1], b[1] + diff_vector[0])
            if other_1 in input and other_2 in input:
                res += 1
    return res//2


if __name__ == "__main__":
    benchmark(main)
    # main()
