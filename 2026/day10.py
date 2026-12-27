from heapq import heappop, heappush
from itertools import count
from time import perf_counter

from utils import benchmark, test
from utils.advent import get_input
from utils.printing import debug_print

SEWN_RC = ((1, 0), (0, 1), (0, -1), (-1, 0))

ROBOT = '@'
SHELTER = 'S'


def parse(raw: str):
    return tuple(tuple(para.splitlines()) for para in raw.split("\n\n"))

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
                # everything is bordered, no need to check bounds
                if (r2, c2) in distances:
                    continue
                if region[r2][c2] == '#':
                    continue
                next_generation.append((r2, c2))
        if len(next_generation) == 0:
            break
        generation = next_generation

    return distances


def part1(raw: str):
    region_list = parse(raw)
    product = 1
    for region in region_list:
        distances =  flood_region(region)
        tot = 0
        for row_idx, row in enumerate(region):
            for col_idx, ch in enumerate(row):
                if ch == SHELTER:
                    tot += distances[(row_idx, col_idx)]
        product *= tot
    return product

def get_start_end_norm(region):
    og_distances = flood_region(tuple(s.replace(SHELTER, 'T')
                                  .replace(ROBOT, SHELTER)
                                  .replace('T', ROBOT) for s in region))
    norm = lambda l: max(og_distances[rc] for rc in l)
    starter_list: list[tuple[int, int]] = []
    solved_list: list[tuple[int, int]] = []
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == ROBOT:
                starter_list.append((row_idx, col_idx))
            elif ch == SHELTER:
                solved_list.append((row_idx, col_idx))
    starter_tuple = tuple(starter_list)
    solved_tuple = tuple(solved_list)
    return starter_tuple, solved_tuple, norm

def find_best(region: tuple[str, ...]) -> int:
    starter_tuple, solved_tuple, norm = get_start_end_norm(region)

    heap = [(norm(starter_tuple) + 0, 0, starter_tuple)]
    distances: dict[tuple[tuple[int, int], ...],int] = dict()
    while heap:
        # pop from the heap a state with the lowest possible max dist + steps taken
        _, steps, rc_tuple = heappop(heap)
        if rc_tuple in distances:
            continue
        distances[rc_tuple] = steps

        if rc_tuple == solved_tuple:
            return steps

        for dr, dc in SEWN_RC:
            new_pos = []
            for r, c in rc_tuple:
                r2, c2 = r + dr, c + dc
                # if not wall use modified, else original
                if region[r2][c2] != '#':
                    new_pos.append((r2, c2))
                else:
                    new_pos.append((r, c))
            new_tuple = tuple(new_pos)
            if new_tuple in distances and distances[new_tuple] <= steps + 1:
                continue
            score = norm(new_tuple) + steps
            heappush(heap, (score, steps + 1, new_tuple))
    assert False

def part2(raw: str):
    region_list = parse(raw)
    tot = 1
    for i, region in enumerate(region_list):
        start = perf_counter()
        tot *= find_best(region)
        end = perf_counter()
        debug_print(f"completed region", i, "in", end-start, "ms")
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

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    test(part2, raw, 1345225728)
    # benchmark(part2, raw)


if __name__ == "__main__":
    main()
