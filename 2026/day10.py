from collections import namedtuple
from collections.abc import Generator
from functools import cache
from heapq import heappop, heappush
from itertools import count, zip_longest
from math import sqrt, inf
from time import perf_counter
from typing import Literal, Callable, Never

from utils import benchmark, test
from utils.advent import get_input
from utils.printing import debug_print

SEWN_RC = ((1,0),(0,1),(0,-1),(-1,0))

ROBOT = '@'
SHELTER = 'S'

def parse(raw: str):
    return tuple(tuple(para.splitlines()) for para in raw.split("\n\n"))

@cache
def flood_region(region: tuple[str, ...]):
    generation: list[tuple[int, int]] = []
    next_generation: list[tuple[int, int]]

    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == ROBOT:
                generation.append((row_idx, col_idx))

    distances: dict[tuple[int, int], int] = dict()
    for i in count():
        next_generation = []
        for rc in generation:
            if rc in distances:
                continue
            distances[rc] = i
            r, c = rc
            for dr, dc in SEWN_RC:
                r2, c2 = r + dr, c + dc
                # everything is bordered, unnecessary
                # if r2 < 0 or r2 >= height or
                if (r2, c2) in distances:
                    continue
                if region[r2][c2] == '#':
                    continue
                next_generation.append((r2,c2))
        if len(next_generation) == 0:
            break
        generation = next_generation

    tot = 0
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == SHELTER:
                tot += distances[(row_idx, col_idx)]
    return tot, distances

def reverse_flood(region: tuple[str, ...]):
    region = tuple(s
                   .replace(SHELTER, 'T')
                   .replace(ROBOT, SHELTER)
                   .replace('T', ROBOT) for s in region)
    return flood_region(region)

def part1(raw: str):
    region_list = parse(raw)
    tot = 1
    for region in region_list:
        tot *= flood_region(region)[0]
    return tot

# LOWER IS BETTER
FirstPlayerState = namedtuple("FirstPlayerState", "norm steps position")
BestPlayerState = namedtuple("BestPlayerState", "expected_dist current_dist position")
Row = namedtuple("Row", "actual_d_end l_1 l_2 l_inf l_neg_inf")

Norm = Callable[[tuple[tuple[int,int], ...]],int|float]
NormDim = Literal[1,2,"inf","-inf"]
def norm_factory(og_distances, dim: NormDim) -> Norm:
    match dim:
        case 1:
            return lambda l: sum(og_distances[rc] for rc in l)
        case 2:
            return lambda l: sqrt(sum(og_distances[rc]**2 for rc in l))
        case "inf":
            return lambda l: max(og_distances[rc] for rc in l)
        case "-inf":
            return lambda l: min(og_distances[rc] for rc in l)
    raise KeyError("unallowed")

@cache
def find_first(region: tuple[str, ...], norm_dim:NormDim=1) -> tuple[int, float, int]:
    _, og_distances = reverse_flood(region)
    norm = norm_factory(og_distances, norm_dim)
    starter_list: list[tuple[int, int]] = []
    solved_list: list[tuple[int, int]]  = []
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == ROBOT:
                starter_list.append((row_idx, col_idx))
            elif ch == SHELTER:
                solved_list.append((row_idx, col_idx))
    starter_tuple = tuple(starter_list)
    solved_tuple = tuple(solved_list)
    del starter_list
    del solved_list

    heap = [FirstPlayerState(norm(starter_tuple), 0, starter_tuple)]
    distances: dict[tuple[tuple[int, int], ...], int] = dict()
    ever_enqueued = {starter_tuple}
    start_time = perf_counter()
    loop_count = 0
    closest = inf
    while heap:
        loop_count += 1
        steps: int
        _, steps, rc_tuple = heappop(heap)
        assert rc_tuple in ever_enqueued
        # if rc_tuple in distances and distances[rc_tuple] <= steps:
        if rc_tuple in distances:
            continue # already part of first discovered path

        if rc_tuple == solved_tuple:
            return steps, perf_counter() - start_time, loop_count # maybe shortest path
        distances[rc_tuple] = steps
        for dr, dc in SEWN_RC:
            any_moved = False
            new_pos = []
            for r,c in rc_tuple:
                r2, c2 = r + dr, c + dc
                # if not wall use modified, else original
                if region[r2][c2] != '#':
                    new_pos.append((r2,c2))
                    any_moved = True
                else:
                    new_pos.append((r,c))
            if not any_moved:
                continue
            new_tuple = tuple(new_pos)
            if new_tuple in ever_enqueued:
                continue
            score = norm(new_tuple)
            if score < closest:
                closest = score
                # debug_print("", end=".")
            ever_enqueued.add(new_tuple)
            heappush(heap, FirstPlayerState(score, steps + 1, new_tuple))
        # assert num_enqueued < 4 not true
    raise Exception("impossible")

def find_best(region: tuple[str, ...]) -> Generator[int]:
    _, og_distances = reverse_flood(region)
    norm = norm_factory(og_distances, "inf")
    starter_list: list[tuple[int, int]] = []
    solved_list: list[tuple[int, int]]  = []
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == '@': # start at the start
                starter_list.append((row_idx, col_idx))
            elif ch == 'S':
                solved_list.append((row_idx, col_idx))
    starter_tuple = tuple(starter_list)
    solved_tuple = tuple(solved_list)
    del starter_list
    del solved_list

    assert norm(starter_tuple) > 0
    assert norm(solved_tuple) == 0

    heap = [BestPlayerState(norm(starter_tuple) + 0, 0, starter_tuple)]
    distances = dict()
    max_norm = find_first(region)[0] + 1
    while heap:
        _, steps, rc_tuple = heappop(heap)
        if rc_tuple in distances and distances[rc_tuple] <= steps:
            continue # not worth exploring

        if rc_tuple == solved_tuple:
            if steps < max_norm:
                yield steps  # shorter path
                max_norm = steps
            continue # no need to enqueue children

        distances[rc_tuple] = steps
        for dr, dc in SEWN_RC:
            any_moved = False
            new_pos = []
            for r,c in rc_tuple:
                r2, c2 = r + dr, c + dc
                # if not wall use modified, else original
                if region[r2][c2] != '#':
                    new_pos.append((r2,c2))
                    any_moved = True
                else:
                    new_pos.append((r,c))
            if not any_moved:
                continue
            new_tuple = tuple(new_pos)
            if new_tuple in distances and distances[new_tuple] <= steps + 1:
                continue
            score = norm(new_tuple) + steps
            heappush(heap, BestPlayerState(score, steps + 1, new_tuple))

def part2(raw: str):
    """
    We're navigating a 2n dimensional subspace with a branching factor of 3
    """
    region_list = parse(raw)

    # L_1 norm is best for find_first
    # norm_dim: NormDim
    # for i in range(3):
    #     for norm_dim in [1,2,"inf", "-inf"]:
    #         tot_time = 0
    #         tot_iters = 0
    #         for idx, region in enumerate(region_list):
    #             value, elapsed, iters = find_first(region, norm_dim)
    #             tot_time += elapsed
    #             tot_iters += iters
    #         print(norm_dim, tot_time, tot_iters, sep='\t')

    backups: list[int] = []
    for idx, region in enumerate(region_list):
        value, time, iters = find_first(region)
        debug_print("found initial value for region", idx, "in", time)
        backups.append(value)
    blerg: tuple[int | None, ...]
    tot = 0
    for blerg in zip(*(find_best(region) for region in region_list)):
        tot = 1
        debug_print(blerg)
        for idx, value in enumerate(blerg):
            if value is None:
                value = backups
            elif value < backups[idx]:
                backups[idx] = value
            tot *= value
        debug_print("best multiplied tot so far:", tot)
    return tot


test1 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

expected1 = 48384

test2 = test1
expected2 = 21 * 16 * 34


def main():
    raw = get_input(__file__)

    # test(part1, test1, expected1)
    # benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
