from collections import deque, Counter
from itertools import count

from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate
from utils.grids import NESW_RC
from utils.printing import debug_print_grid

SimpleCell = tuple[int, int, int, int] | tuple[None, None, None, None]
Cell = tuple[int|None,int|None,int|None,int|None,]

traces = {
    '.': (None, None, None,None),
    "#": (0, 0, 0, 0),

    "-": (0, 1, 0, 1),
    "|": (1, 0, 1, 0),

    "F": (0, 1, 1, 0),
    "7": (0, 0, 1, 1),
    "L": (1, 1, 0, 0),
    "J": (1, 0, 0, 1),
}

untrace = {v: k for k, v in traces.items()}

costs = {
    '.': 0,
    "#": 0,

    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def unparse(atlas: list[list[SimpleCell]]):
    return [[untrace[x] for x in row] for row in atlas]


@degenerate
def parse(raw: str):
    return [[traces[ch] for ch in line] for line in raw.splitlines()]


def fill_map(atlas: list[list[SimpleCell]]):
    height = len(atlas)
    width = len(atlas[0])

    q: deque[tuple[int, int]] = deque()
    # initial seeding
    for r in range(height):
        for c in range(width):
            if atlas[r][c] == traces['.']:
                q.appendleft((r, c))

    while q:
        r, c = q.pop()
        wip: list[int | None] = [None] * 4
        for i in range(4):
            dr, dc = NESW_RC[i]
            r2, c2 = r + dr, c + dc
            # border
            if r2 not in range(height) or c2 not in range(width):
                wip[i] = 0
                continue
            # unknown
            neighbor = atlas[r2][c2]
            if neighbor == traces['.']:
                continue
            # known
            wip[i] = neighbor[(i + 2) % 4]
        # filling out
        cnt = Counter(wip)
        if cnt[0] == 2:
            new = tuple(i if i is not None else 1 for i in wip)
            ass = Counter(new)
            assert ass[0] == 2
            assert ass[1] == 2
        elif cnt[1] == 2:
            new = tuple(i if i is not None else 0 for i in wip)
            ass = Counter(new)
            assert ass[0] == 2
            assert ass[1] == 2
        else:
            continue  # dud
        atlas[r][c] = new
        # debug_print_grid(unparse(atlas))
        for i in range(4):
            dr, dc = NESW_RC[i]
            r2, c2 = r + dr, c + dc
            if r2 not in range(height) or c2 not in range(width):
                continue
            if atlas[r2][c2] == traces['.']:
                q.appendleft((r2, c2))


def calc_cost(atlas: list[list[str]]):
    tot = 0
    for r, row in enumerate(atlas):
        for c, ch in enumerate(row):
            tot += costs[ch] * (1 + r + 1000 * c)
    return tot

def part1a(raw: str):
    atlas = parse(raw)
    fill_map(atlas)
    return "\n".join( "".join(line) for line in unparse(atlas))


def part1(raw: str):
    atlas = parse(raw)
    fill_map(atlas)
    # debug_print_grid(unparse(atlas))
    return calc_cost(unparse(atlas))


def part2(raw: str):
    parse(raw)


test0 = """...
.#.
..."""

expected0a = """F-7
|#|
L-J"""

expected0 = 50104

test1 = """...#..
......
F...F.
L..7..
......
...#.."""

expected1a = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""

expected1 = 290521

test2 = test1
expected2 = None

test2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

expected2 = 1853455

expected2a = """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""


def main():
    raw = get_input(__file__)

    test(part1a, test0, expected0a)
    test(part1a, test1, expected1a)
    test(part1a, test2, expected2a)

    test(part1, test0, expected0)
    test(part1, test1, expected1)
    test(part1, test2, expected2)
    benchmark(part1, raw)

    # test(part2, test2, expected2)
    # benchmark(part2, raw)


if __name__ == "__main__":
    main()
