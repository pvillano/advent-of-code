from itertools import product

from tqdm import tqdm

from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate

TREE = '#'

@degenerate
def parse(raw: str):
    return raw.splitlines()


def part1(raw: str):
    atlas = parse(raw)
    height = len(atlas)
    width = len(atlas[0])
    squares = 0
    for row in range(height):
        for col in range(width):
            for w in range(1, min(height - row, width - col)):
                s = 0
                for r,c in product((row, row + w), (col, col + w)):
                    if atlas[r][c] == TREE:
                        s += 1
                if s == 4:
                    squares += 1
    return squares



def part2(raw: str):
    # theorem: every square has a topmost corner
    atlas = parse(raw)
    height = len(atlas)
    width = len(atlas[0])
    seen = set()
    mab = max(width, height)

    def is_square(pts):
        s = 0
        if len(set(pts)) < 4:
            return False
        for r, c in pts:
            if r not in range(height) or c not in range(width):
                return False
            if atlas[r][c] == TREE:
                s += 1
        return s == 4

    for row in tqdm(range(height)):
        for col in range(width):
            for a in range(mab):
                for b in range(mab):
                    pts = ((row, col+a),(row+b, col),(row+a+b, col+b),(row+a, col+a+b),)
                    if is_square(pts):
                        seen.add(tuple(sorted(pts)))
    return len(seen)


test1 = """#.#.#
.....
#.#.#
.....
#.#.#
"""

expected1 = 5

test2 = test1
expected2 = 6


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
