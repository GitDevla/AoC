import sys
from pathlib import Path
from typing import Counter

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.utils import *

FILE = "input/day02.txt"


def main():
    pt1()
    pt2()


def pt1():
    # Test
    test_input = """obbvb"""
    test_input = parse(read_test(test_input))
    test(task1(test_input), 16)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 1 solution: {task1(input)}")


def pt2():
    # Test
    test_input = """rybryb"""
    test_input = parse(read_test(test_input))
    test(task2(test_input), 32)

    # Solution
    input = read_file(FILE)
    input = parse(input)
    print(f"Task 2 solution: {task2(input)}")


#########################################################


def parse(input):
    return [c for c in input[0]]


def task1(input):
    checkpoints = "roygbv"
    res = 0
    for target in input:
        dist = checkpoints.index(target) - (res % len(checkpoints))
        if dist < 0:
            dist += len(checkpoints)
        res += dist + 1
    return res - 1


def task2(input):
    checkpoints = "roygbv"
    res = 0
    target = None
    while len(input) > 0 or target is not None:
        if checkpoints[res % len(checkpoints)] == target or target is None:
            if len(input) > 0:
                # target = input.pop(0)
                avaliable_targets = set(input)
                farthest_target = None
                nextcheckpoints = reversed(checkpoints[res % len(checkpoints)+1:] + checkpoints[:res % len(checkpoints)] + checkpoints[res % len(checkpoints)])
                nextcheckpoints = list(nextcheckpoints)
                for nextcheckpoint in nextcheckpoints:
                    if nextcheckpoint in avaliable_targets:
                        farthest_target = nextcheckpoint
                        break
                if farthest_target is not None:
                    target = farthest_target
                    input.remove(farthest_target)
            else:
                target = None
        res += 1
    return res - 1


if __name__ == "__main__":
    benchmark(main)
    # main()
