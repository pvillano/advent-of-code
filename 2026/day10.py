from collections import namedtuple
from heapq import heappop, heappush_max, heappop_max, heappush
from itertools import count

from utils import benchmark, test
from utils.advent import get_input
from utils.printing import debug_print

SEWN_RC = ((1,0),(0,1),(0,-1),(-1,0))

def parse(raw: str):
    return [para.splitlines() for para in raw.split("\n\n")]

def flood_region(region: list[str]):
    generation: list[tuple[int, int]] = []
    next_generation: list[tuple[int, int]]

    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == '@':
                generation.append((row_idx, col_idx))
    distances = dict()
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

# LOWER IS BETTER, LOSS IS NEGATIVE
PlayerState = namedtuple("PlayerState", "loss steps position")

def storm_region(region: list[str]):
    _, og_distances = flood_region(region)
    starter_list: list[tuple[int, int]] = []
    solved_list = []
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == 'S': # we use the end as the start
                starter_list.append((row_idx, col_idx))
            elif ch == '@':
                solved_list.append((row_idx, col_idx))
    solved_tuple = tuple(solved_list)
    distances = dict()

    heap = [PlayerState(0, 0, tuple(starter_list))]
    max_steps = 2**15
    while heap:
        _, steps, rc_tuple = heappop(heap)
        if steps >= max_steps:
            continue # can't be part of shortest path
        if rc_tuple in distances and distances[rc_tuple] <= steps:
            continue # already part of shortest path
        if rc_tuple == solved_tuple and steps < max_steps:
            yield steps # maybe shortest path
            max_steps = steps
            distances[rc_tuple] = steps
            continue
        distances[rc_tuple] = steps
        any_moved = False
        for dr, dc in SEWN_RC:
            new_pos = []
            for r,c in rc_tuple:
                r2, c2 = r + dr, c + dc
                if region[r2][c2] != '#':
                    new_pos.append((r2,c2))
                    any_moved = True
                else:
                    new_pos.append((r,c))
            if not any_moved:
                continue
            new_tuple = tuple(new_pos)
            if new_tuple in distances:
                continue
            score = sum(og_distances[rc] for rc in new_tuple)
            heappush(heap, PlayerState(score, steps + 1, new_tuple))


def part2(raw: str):
    """
    We're navigating a 2n dimensional subspace with a branching factor of 3-4

    """
    region_list = parse(raw)
    tot = 1
    for idx, region in enumerate(region_list):
        print("working on region", idx)
        for steps in storm_region(region):
            print(steps, end=", ")
            print()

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
