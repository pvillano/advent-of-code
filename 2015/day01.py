from collections import Counter

from utils import benchmark, get_day

test = """()())"""


def parse(raw: str):
    return raw.strip()


def part1(raw: str):
    parens = parse(raw)
    c = Counter(parens)
    return c["("] - c[")"]


def part2(raw: str):
    parens = parse(raw)
    floor = 0
    for idx, ch in enumerate(parens):
        if ch == "(":
            floor += 1
        else:
            floor -= 1
        if floor == -1:
            return idx + 1


def main():
    raw = get_day(1, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
