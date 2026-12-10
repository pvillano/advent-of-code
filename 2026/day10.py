from idlelib import window
from itertools import count

from utils import benchmark, test
from utils.advent import get_input
from utils.grids import NESW_RC
from utils.itertools2 import degenerate
from utils.printing import debug_print


def parse(raw: str):
    return [para.splitlines() for para in raw.split("\n\n")]

def flood_region(region: list[str]):
    height = len(region)
    width = len(region[0])
    generation: list[tuple[int, int]] = []
    next_generation: list[tuple[int, int]] = []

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
            r, c = rc
            distances[rc] = i
            for dr, dc in NESW_RC:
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
    return tot



def part1(raw: str):
    region_list = parse(raw)
    tot = 1
    for region in region_list:
        tot *= flood_region(region)
    return tot


def part2(raw: str):
    parse(raw)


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
expected2 = None


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
