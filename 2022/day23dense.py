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
    pairwise, islice,
)
from math import sqrt, floor, ceil, gcd, sin, cos, atan2

from tqdm import tqdm

from otqdm import otqdm

from utils import benchmark, debug_print, debug_print_grid, debug_print_sparse_grid, get_day, pipe

from utils.parsing import extract_ints

test = """....#..
..###.#
#...#.#
.#...##
#.###..
##.#.##
.#..#.."""

raw = get_day(23, test)
lines = raw.split("\n")


# def part1():
#     elves = []
#     for r, line in enumerate(lines):
#         for c, char in enumerate(line):
#             if char == "#":
#                 elves.append((r, c))
#     elves = set(elves)
#     elf_count = len(elves)
#     directions = ((-1, 0), (1, 0), (0, -1), (0, 1), )
#     directions = [tuple((-1, 0, 1) if a == 0 else (a,) for a in pair) for pair in directions]
#     directions = deque(directions)
#     debug_print(directions)
#     bumped = True
#     debug_print(f"== Initial State ==")
#     debug_print_sparse_grid(set(elves), transpose=True)
#     for i in range(10):
#         proposals = []
#         for elf in elves:
#             # check if no elves around
#             has_neighbours = False
#             for dr, dc in product((-1, 0, 1), (-1, 0, 1)):
#                 neighbour = elf[0] + dr, elf[1] + dc
#                 if neighbour in elves and neighbour != elf:
#                     has_neighbours = True
#                     break
#             pdr, pdc = (0, 0)
#             if has_neighbours:
#                 for direction in directions:
#                     blocked = False
#                     for dr, dc in product(*direction):
#                         neighbour = elf[0] + dr, elf[1] + dc
#                         if neighbour in elves:
#                             blocked = True
#                             break
#                     if not blocked:
#                         pdr, pdc = tuple(r[len(r) // 2] for r in direction)
#                         break
#             proposals.append((elf[0] + pdr, elf[1] + pdc))
#         assert len(proposals) == elf_count
#         counts = Counter(proposals)
#         new_elves = []
#         for elf, proposal in zip(elves, proposals):
#             if counts[proposal] == 1:
#                 new_elves.append(proposal)
#             else:
#                 new_elves.append(elf)
#         assert len(new_elves) == elf_count
#         # if new_elves == elves:
#         #     break
#         elves = new_elves
#         directions.append(directions.popleft())
#         debug_print(f"== End of Round {i+1} ==")
#         debug_print_sparse_grid(set(elves), transpose=True)
#     width = max(r[0] for r in elves) - min(r[0] for r in elves) +1
#     height = max(r[1] for r in elves) - min(r[1] for r in elves) +1
#     area = width * height - elf_count
#     debug_print(f"{width=} {height=} {area=}")
#     return area

def grow(elf_grid: deque[deque]):
    if any(line[0] == "#" for line in elf_grid):
        for line in elf_grid:
            line.appendleft(".")
    if any(line[-1] == "#" for line in elf_grid):
        for line in elf_grid:
            line.append(".")
    if "#" in elf_grid[0]:
        elf_grid.appendleft(deque(["."] * len(elf_grid[0])))
    if "#" in elf_grid[-1]:
        elf_grid.append(deque(["."] * len(elf_grid[0])))


def mega_iterator(elves):
    for top_mid_bot in zip(*[islice(elves, i, None) for i in range(3)]):
        trows = [zip(*[islice(row, i, None) for i in range(3)]) for row in top_mid_bot]
        for _3x3 in zip(*trows):
            yield _3x3


def mega_iterator(elves):
    for top_mid_bot in zip(*[islice(elves, i, None) for i in range(3)]):
        for _3x3 in zip(*[zip(*[islice(row, j, None) for j in range(3)]) for row in top_mid_bot]):
            yield _3x3


def part2():
    elves = deque(deque(line) for line in lines)
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1),)
    directions = [tuple((-1, 0, 1) if a == 0 else (a,) for a in pair) for pair in directions]
    directions = deque(directions)
    debug_print(directions)
    # debug_print(f"== Initial State ==")
    # debug_print_grid(elves)
    # for i in tqdm(count(1)):
    for i in mega_iterator(elves):
        debug_print('\n'.join("".join(row) for row in i), end="\n\n")

    # return i


if __name__ == "__main__":
    # benchmark(part1)
    benchmark(part2)
