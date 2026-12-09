from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate
from utils.parsing import extract_ints


@degenerate
def parse(raw: str):
    return raw


def part1(raw: str):
    for line in raw.splitlines():
        var, rest = line.split(" is ")
        if rest.startswith("at"):
            x,y = extract_ints(rest)
            pass
        elif rest.startswith("between"):
            pass
        elif "between" in rest:
            pass
        else:
            assert False


def part2(raw: str):
    parse(raw)


test1 = """"""

expected1 = None

test2 = test1
expected2 = None


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
