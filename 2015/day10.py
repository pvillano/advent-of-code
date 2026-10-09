from itertools import groupby

from utils import benchmark, get_day, debug_print

test = """1"""


def parse(raw: str):
    return list(map(int, raw))


def part1(raw: str):
    cur = parse(raw)
    def helper(l):
        for k, g in groupby(l):
            yield len(list(g))
            yield k
    for i in range(40):
        cur = list(helper(cur))
        debug_print(cur)
    return len(cur)


def part2(raw: str):
    cur = parse(raw)
    def helper(l):
        for k, g in groupby(l):
            yield len(list(g))
            yield k
    for i in range(50):
        cur = list(helper(cur))
        debug_print(cur)
    return len(cur)


def main():
    raw = get_day(10, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
