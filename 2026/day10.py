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


def storm_region(region: list[str]):
    _, distances = flood_region(region)
    starter_list: list[tuple[int, int]] = []
    solved_list = []
    for row_idx, row in enumerate(region):
        for col_idx, ch in enumerate(row):
            if ch == '@':
                starter_list.append((row_idx, col_idx))
            elif ch == 'S':
                solved_list.append((row_idx, col_idx))
    solved_tuple = tuple(solved_list)
    generation  = [tuple(starter_list)]
    distances = dict()

    for i in count():
        next_generation = []
        for rc_tuple in generation:
            if rc_tuple in distances:
                continue
            if rc_tuple == solved_tuple:
                return i
            distances[rc_tuple] = i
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
                next_generation.append(new_tuple)
        assert len(next_generation) != 0
        generation = next_generation
    assert False


def part2(raw: str):
    """
    We're navigating a 2n dimensional subspace with a branching factor of 3-4

    """
    region_list = parse(raw)
    tot = 1
    for idx, region in enumerate(region_list):
        print("working on region", idx)
        tot *= storm_region(region)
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
