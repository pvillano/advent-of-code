from itertools import count
from math import sqrt

from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate
from utils.otqdm import otqdm
from utils.parsing import extract_ints
from utils.printing import debug_print


def parse(raw: str) -> tuple[str, int, int]:
    seed = raw.split()[1]
    start, length = extract_ints(raw)
    return seed, start, length


def part1(raw: str):
    seed, start, length = parse(raw)
    work = list(seed)
    # for i in otqdm(range(2 * int(sqrt(start + length)))):
    for i in count():
        debug_print(work)
        work.extend(reversed(work[i:2*i+1]))
        debug_print(work)
        debug_print()
        if len(work) > start + length:
            return "".join(work[start - 1: start + length - 1])



def part2(raw: str):
    seed, start, length = parse(raw)
    start += 100_000_000_000_000


test1 = """Seed: abcde
Password start: 60
Password length: 8"""

expected1 = "dceacbed"

test2 = test1
expected2 = "edebcaac"


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
