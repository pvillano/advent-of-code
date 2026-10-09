import operator
from collections import defaultdict, deque, Counter
from copy import copy, deepcopy
from functools import cache, lru_cache, partial, reduce
from itertools import (
    accumulate,
    count,
    cycle,
    product,
    permutations,
    combinations,
    pairwise,
)
from math import sqrt, floor, ceil, gcd, sin, cos, atan2

from otqdm import otqdm

from utils import benchmark, debug_print, debug_print_grid, debug_print_sparse_grid, get_day, pipe

from utils.parsing import extract_ints

test = """1=-0-2
12111
2=0=
21
2=01
111
20012
112
1=-1=
1-12
12
1=
122"""

raw = get_day(25, test)
lines = raw.split("\n")


def balanced_quinary_to_int(s: str):
    return reduce(lambda n, ch: n*5 + "=-012".index(ch) - 2, s, initial=0)


def int_to_balanced_quinary(i: int):
    if not i:
        return ""
    i, digit = divmod(i, 5)
    if digit > 2:
        i += 1
    return "012=-"[digit] + int_to_balanced_quinary(i)


def part1():
    return int_to_balanced_quinary(sum(reduce(lambda a, b: a*5 + "=-012".index(b) - 2, s, 0) for s in lines))


def part2():
    pass


if __name__ == "__main__":
    benchmark(part1)
    benchmark(part2)
