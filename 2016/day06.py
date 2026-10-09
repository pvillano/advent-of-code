from collections import Counter

from utils import benchmark, get_day, test
from utils.itertools2 import transpose

test1 = """eedadn
drvtee
eandsr
raavrd
atevrs
tsrnev
sdttsa
rasrtv
nssdts
ntnada
svetve
tesnvt
vntsnd
vrdear
dvrsen
enarar"""

expected1 = "easter"

test2 = test1
expected2 = "advent"


def parse(raw: str):
    return raw.splitlines()


def part1(raw: str):
    lines = parse(raw)
    return "".join([Counter(line).most_common(1)[0][0] for line in transpose(lines)])


def part2(raw: str):
    lines = parse(raw)
    return "".join([Counter(line).most_common()[-1][0] for line in transpose(lines)])


def main():
    test(part1, test1, expected1)
    raw = get_day(6, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
