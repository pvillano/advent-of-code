from utils import benchmark, get_day, test

test1 = """"""

expected1 = None

test2 = test1
expected2 = None


def parse(raw: str):
    return raw.splitlines()


def part1(raw: str):
    lines = parse(raw)


def part2(raw: str):
    lines = parse(raw)


def main():
    test(part1, test1, expected1)
    raw = get_day(15, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
