import re
from itertools import groupby
from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate


@degenerate
def parse(raw: str):
    return raw.splitlines()


def measure_line(line: str):
    for num_sets in range(1, len(line) + 1):
        sets = [set() for _ in range(num_sets)]
        for j, elem in enumerate(line):
            if elem != "?":
                sets[j % num_sets].add(elem)
        if all([len(k) <= 1 for k in sets]):
            return num_sets
    assert False

def part1(raw: str):
    lines = parse(raw)
    tot = 0
    for line in lines:
        tot += measure_line(line)
    return tot

def part2(raw: str):
    return measure_line(raw.replace("\n",""))


test2 = "test1"
expected2 = None


def main():
    raw = get_input(__file__)

    test(part1, "rgbrgbrgbr", 3)
    test(part1, "?rv", 2)
    test(part1, "o??v???y", 5)
    test(part1, "??bg?v??", 4)
    test(part1, "??b?????", 1)
    test(part1, "???", 1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
