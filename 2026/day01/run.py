import sys
from pathlib import Path
from typing import Counter

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.utils import *

FILE = "input/day01.txt"


def main():
    pt1()
    pt2()


def pt1():
    # Test
    test_input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    test_input = parse(read_test(test_input))
    test(task1(test_input), 186276)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 1 solution: {task1(input)}")


def pt2():
    # Test
    test_input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    test_input = parse(read_test(test_input))
    test(task2(test_input), 193050)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 2 solution: {task2(input)}")


#########################################################


def parse(input):
    a = []
    for line in input:
        asd = int(line)
        a.append(asd)
    return a


def task1(input):
    count = Counter(input)
    most_common = count.most_common(3)
    res = 1
    for i in most_common:
        res *= i[0]
    return res


def task2(input):
    count = Counter(input)
    least_common = sorted([x for x in count.most_common()], key=lambda x: x[1])[:3]
    res = 1
    for i in least_common:
        res *= i[0]
    return res


if __name__ == "__main__":
    benchmark(main)
    main()
