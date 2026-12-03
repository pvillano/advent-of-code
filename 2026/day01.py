from collections import Counter

from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate


@degenerate
def parse(raw: str):
    for line in raw.splitlines():
        yield int(line)


def part1(raw: str):
    l = Counter(parse(raw)).most_common(3)
    return l[0][0] * l[1][0] * l[2][0]


def part2(raw: str):
    l = Counter(parse(raw)).most_common()[-3:]
    return l[0][0] * l[1][0] * l[2][0]


test1 = """57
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

expected1 = 186276

test2 = test1
expected2 = 193050


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
