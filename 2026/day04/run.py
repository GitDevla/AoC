import sys
from pathlib import Path
from typing import Counter

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.utils import *

FILE = "input/day04.txt"


def main():
    pt1()
    pt2()


def pt1():
    # Test
    test_input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???#"""
    test_input = parse(read_test(test_input))
    test(task1(test_input), 16)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 1 solution: {task1(input)}")


def pt2():
    # Test
    test_input = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""
    test_input = parse(read_test(test_input))
    test(task2(test_input), 16)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 2 solution: {task2(input)}")


#########################################################


def parse(input):
    return [list(line) for line in input]


def task1(input):
    res = 0
    for line in input:
        for i in range(len(line)):
            possible_substring = line[:i+1]
            best = -1
            good = True
            for next_substring_start in range(i+1, len(line), len(possible_substring)):
                next_substring = line[next_substring_start:next_substring_start+len(possible_substring)]
                for j in range(len(possible_substring)):
                    if next_substring_start+j >= len(line):
                        break
                    if possible_substring[j] == "?":
                        possible_substring[j] = next_substring[j]
                    elif next_substring[j] == "?":
                        continue
                    elif possible_substring[j] != next_substring[j]:
                        good = False
                        break
                if not good:
                    break
            if good and best== -1:
                best = len(possible_substring)
                break
        res += best
    return res



def task2(input):
    flat_list = [item for sublist in input for item in sublist]
    return task1([flat_list])


if __name__ == "__main__":
    benchmark(main)
    # main()
