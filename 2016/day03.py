from itertools import batched

from utils import benchmark, get_day, test, extract_ints
from utils.itertools2 import transpose

test1 = """5 10 25"""

expected1 = 0

test2 = test1
expected2 = None


def parse(raw: str):
    return [extract_ints(line) for line in raw.splitlines()]


def part1(raw: str):
    tris = parse(raw)
    possible = 0
    for a, b, c in tris:
        ma = max(a, b, c)
        p = sum((a, b, c))
        if ma < p / 2:
            possible += 1
    return possible


def part2(raw: str):
    tris = parse(raw)
    possible = 0
    for batch in batched(tris, 3):
        for a, b, c in transpose(batch):
            ma = max(a, b, c)
            p = sum((a, b, c))
            if ma < p / 2:
                possible += 1
    return possible


def main():
    test(part1, test1, expected1)
    raw = get_day(3, override=True)
    benchmark(part1, raw)
    # test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
