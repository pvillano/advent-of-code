from collections import Counter

from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate


@degenerate
def parse(raw: str):
    for ch in raw:
        yield "roygbv".index(ch)


def part1(raw: str):
    steps = 0
    here = 0
    for digit in parse(raw):
        step = (digit - here) % 6
        if step == 0:
            step += 6
        steps += step
        here = digit
    return steps


def part2(raw: str):
    counts = Counter(parse(raw))
    pos = 0
    if 0 in counts:
        pos = counts[0] * 6
    for i in [5,4,3,2,1]:
        if i in counts:
            pos += (i - pos) % 6
            pos += (counts[i] - 1) * 6
    return pos




test1 = """"""

expected1 = None

test2 = test1
expected2 = None


def main():
    raw = get_input(__file__)

    # test(part1, "obbvb", 16)
    # test(part1, "roygbv", 11)
    # test(part1, "vbgyor", 30)
    # test(part1, "vvvvvv", 35)
    # benchmark(part1, raw)

    test(part2, "rybryb", 32)
    test(part2, "vrvbvg", 33)
    test(part2, "groovyyoyo", 55)
    test(part2, "roygbvroygbvroygbv", 103)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
