from collections import namedtuple
from functools import cache
from heapq import heappop, heappush
from itertools import count
from math import sqrt
from typing import Literal, Callable

from utils import benchmark, test
from utils.advent import get_input
from utils.printing import debug_print

SEWN_RC = ((1,0),(0,1),(0,-1),(-1,0))

def parse(raw: str):
    return tuple(tuple(para.splitlines()) for para in raw.split("\n\n"))

@cache
def flood_region(region: tuple[str]):
    generation: list[tuple[int, int]] = []
    next_generation: list[tuple[int, int]]

    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == '@':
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
            if ch == 'S':
                tot += distances[(row_idx, col_idx)]
    debug_print("region total:", tot)
    return tot, distances



def part1(raw: str):
    region_list = parse(raw)
    tot = 1
    for region in region_list:
        tot *= flood_region(region)[0]
    return tot

# LOWER IS BETTER
FirstPlayerState = namedtuple("PlayerState", "norm steps position")

Norm = Callable[[tuple[tuple[int,int], ...]],int|float]
def norm_factory(region: tuple[str, ...], dim: Literal[1,2]| Literal["inf"]| Literal["-inf"]) -> Norm:
    _, og_distances = flood_region(region)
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

def find_first(region: tuple[str, ...]):
    norm = norm_factory(region, 2)
    _, og_distances = flood_region(region)
    starter_list: list[tuple[int, int]] = []
    solved_list: list[tuple[int, int]]  = []
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == 'S': # we use the end as the start
                starter_list.append((row_idx, col_idx))
            elif ch == '@':
                solved_list.append((row_idx, col_idx))
    starter_tuple = tuple(starter_list)
    solved_tuple = tuple(solved_list)
    del starter_list
    del solved_list

    heap = [FirstPlayerState(norm(starter_tuple), 0, starter_tuple)]
    distances = dict()
    ever_enqueued = {starter_tuple}
    while heap:
        _, steps, rc_tuple = heappop(heap)
        assert rc_tuple in ever_enqueued
        # if rc_tuple in distances and distances[rc_tuple] <= steps:
        if rc_tuple in distances:
            continue # already part of first discovered path

        if rc_tuple == solved_tuple:
            return steps # maybe shortest path
        distances[rc_tuple] = steps
        num_enqueued = 0
        enqueued = []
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
            ever_enqueued.add(new_tuple)
            enqueued.append(new_tuple)
            heappush(heap, FirstPlayerState(score, steps + 1, new_tuple))
            num_enqueued += 1
        # assert num_enqueued < 4 remember the mirror isles!
    raise Exception("impossible")

def part2(raw: str):
    """
    We're navigating a 2n dimensional subspace with a branching factor of 3
    """
    region_list = parse(raw)
    tot = 1
    for idx, region in enumerate(region_list):
        print("working on region", idx)
        steps = find_first(region)
        tot *= steps
        print(idx, steps)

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
