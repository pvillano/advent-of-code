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
from math import sqrt, floor, ceil, gcd, sin, cos, atan2, lcm

from otqdm import otqdm

from utils import benchmark, debug_print, debug_print_grid, debug_print_sparse_grid, get_day, pipe

from utils.parsing import extract_ints

test = """#.######
#>>.<^<#
#.<..<<#
#>v.><>#
#<^v^^>#
######.#"""

raw = get_day(24, test, override=True)
lines = raw.split("\n")
UDLR = "^v<>"


def parse():
    atoi = {c: i for i, c in enumerate(UDLR)}
    udlr = {fac: [[False] * (len(lines[0]) - 2) for __ in range(len(lines) - 2)] for fac in UDLR}
    for row, line in enumerate(lines[1:-1]):
        for col, ch in enumerate(line[1:-1]):
            if ch in udlr:
                udlr[ch][row][col] = True
    return udlr


def blocked(data, row, col, t, num_rows, num_cols):
    if data["^"][(row + t) % num_rows][col]:
        return True
    if data["v"][(row - t) % num_rows][col]:
        return True
    if data["<"][row][(col + t) % num_cols]:
        return True
    if data[">"][row][(col - t) % num_cols]:
        return True
    return False


def part1():
    # print(f"{len(lines)-2=} {len(lines[0])-2=}")
    blizzards = parse()
    num_rows = len(blizzards["<"])
    num_cols = len(blizzards[">"][0])
    t_mod = lcm(num_rows, num_cols)
    q = deque()
    q.appendleft((-1, 0, 0))
    seen_at: dict = {(-1, 0, 0): 0}
    while q:
        r, c, t = q.pop()
        for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1), (0, 0)]:
            rr, cc, tt = r + dr, c + dc, t + 1
            if rr == num_rows and cc == num_cols - 1:
                return rr, cc, tt
            if rr not in range(num_rows) or cc not in range(num_cols):
                if not (rr == -1 and cc == 0):
                    continue

            if blocked(blizzards, rr, cc, tt, num_rows, num_cols) and not (rr == -1 and cc == 0):
                continue
            if (rr, cc, tt % t_mod) in seen_at:
                t_seen = seen_at[(rr, cc, tt % t_mod)]
                if t_seen > tt:
                    seen_at[(rr, cc, tt % t_mod)] = tt
                    q.appendleft((rr, cc, tt))
            else:
                q.appendleft((rr, cc, tt))
                seen_at[(rr, cc, tt % t_mod)] = tt
    pass


def part_n(initial=(-1, 0, 0)):
    # print(f"{len(lines)-2=} {len(lines[0])-2=}")
    blizzards = parse()
    num_rows = len(blizzards["<"])
    num_cols = len(blizzards[">"][0])
    t_mod = lcm(num_rows, num_cols)
    q = deque()
    q.appendleft(initial)
    initial_rc = initial[0], initial[1]
    if initial_rc == (-1, 0):
        final = (num_rows, num_cols - 1)
    else:
        final = (-1, 0)

    seen_at: dict = {(initial[0], initial[1], initial[2] % t_mod): initial[2]}
    while q:
        r, c, t = q.pop()
        for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1), (0, 0)]:
            rr, cc, tt = r + dr, c + dc, t + 1
            if (rr, cc) == final:
                return rr, cc, tt
            if rr not in range(num_rows) or cc not in range(num_cols):
                if not (rr, cc) == initial_rc:
                    continue
            if not (rr, cc) == initial_rc and blocked(blizzards, rr, cc, tt, num_rows, num_cols):
                continue
            if (rr, cc, tt % t_mod) in seen_at:
                t_seen = seen_at[(rr, cc, tt % t_mod)]
                if t_seen > tt:
                    seen_at[(rr, cc, tt % t_mod)] = tt
                    q.appendleft((rr, cc, tt))
            else:
                q.appendleft((rr, cc, tt))
                seen_at[(rr, cc, tt % t_mod)] = tt


def part2():
    return part_n(part_n(part_n()))


if __name__ == "__main__":
    # benchmark(part1)
    benchmark(part2)
