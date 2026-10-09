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


def part2():
    elves = []
    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            if char == "#":
                elves.append((r, c))
    elves = set(elves)
    elf_count = len(elves)
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1), )
    directions = [tuple((-1, 0, 1) if a == 0 else (a,) for a in pair) for pair in directions]
    directions = deque(directions)
    debug_print(directions)
    bumped = True
    debug_print(f"== Initial State ==")
    debug_print_sparse_grid(set(elves), transpose=True)
    for i in tqdm(count(1)):
        proposals = []
        for elf in elves:
            # check if no elves around
            has_neighbours = False
            for dr, dc in product((-1, 0, 1), (-1, 0, 1)):
                neighbour = elf[0] + dr, elf[1] + dc
                if neighbour in elves and neighbour != elf:
                    has_neighbours = True
                    break
            pdr, pdc = (0, 0)
            if has_neighbours:
                for direction in directions:
                    blocked = False
                    for dr, dc in product(*direction):
                        neighbour = elf[0] + dr, elf[1] + dc
                        if neighbour in elves:
                            blocked = True
                            break
                    if not blocked:
                        pdr, pdc = tuple(r[len(r) // 2] for r in direction)
                        break
            proposals.append((elf[0] + pdr, elf[1] + pdc))
        assert len(proposals) == elf_count
        counts = Counter(proposals)
        new_elves = []
        for elf, proposal in zip(elves, proposals):
            if counts[proposal] == 1:
                new_elves.append(proposal)
            else:
                new_elves.append(elf)
        assert len(new_elves) == elf_count
        if new_elves == elves:
            break
        elves = new_elves
        directions.append(directions.popleft())
        debug_print(f"== End of Round {i+1} ==")
        debug_print_sparse_grid(set(elves), transpose=True)
    return i


if __name__ == "__main__":
    # benchmark(part1)
    benchmark(part2)
