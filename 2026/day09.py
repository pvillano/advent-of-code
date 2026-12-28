from collections import deque, Counter
from collections.abc import Collection, Sequence
from typing import cast

from utils import benchmark, test
from utils.UnionFind.UndoableUnionFind import UndoableUnionFind
from utils.advent import get_input
from utils.itertools2 import degenerate, flatten
from utils.grids import NESW_RC
from utils.printing import debug_print

from day09lib import *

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
    "?": -2**15
}


def unparse(atlas: Sequence[Sequence[FrozenCell | LiveCell]]):
    # The type error is kind of wrong because we're getting with a default
    return [[untrace.get(cast(SimpleCell, tuple(x)), "?") for x in row] for row in atlas]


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
        new: SimpleCell
        if cnt[0] == 2:
            new = cast(SimpleCell, tuple(i if i is not None else 1 for i in wip))
            ass = Counter(new)
            assert ass[0] == 2
            assert ass[1] == 2
        elif cnt[1] == 2:
            new = cast(SimpleCell, tuple(i if i is not None else 0 for i in wip))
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

def part1a(raw: str) -> str:
    atlas = parse(raw)
    fill_map(atlas)
    return "\n".join( "".join(line) for line in unparse(atlas))


def part1(raw: str) -> int:
    atlas = parse(raw)
    fill_map(atlas)
    # debug_print_grid(unparse(atlas))
    return calc_cost(unparse(atlas))

def incomplete(cell: Collection[int|None]):
    return any(ch is None for ch in cell)


def fill_map2(_atlas: list[list[FrozenCell]]) -> tuple[UncertainAtlas, UnionFind[tuple[int, int]]]:
    atlas = [[list(cell) for cell in row] for row in _atlas]
    height = len(atlas)
    width = len(atlas[0])
    q: deque[tuple[int, int]] = deque()

    union_find: UnionFind[tuple[int, int]] = UnionFind()

    # seed queue and union-find
    for r in range(height):
        for c in range(width):
            if incomplete(atlas[r][c]):
                q.appendleft((r, c))
            if _atlas[r][c] != traces['#']:
                union_find.add((r,c))

    # initial dual normalization and unioning
    # each cell PULLS from neighbors and border
    for r in range(height):
        for c in range(width):
            cell = atlas[r][c]
            for i in range(4):
                if cell[i] is not None:
                    continue
                dr, dc = NESW_RC[i]
                r2, c2 = r + dr, c + dc
                # border
                if r2 not in range(height) or c2 not in range(width):
                    cell[i] = 0
                    continue
                neighbor = atlas[r2][c2]
                if neighbor[(i + 2) % 4] is not None:
                    cell[i] = neighbor[(i + 2) % 4]
                    if cell[i] == 1:
                        union_find.union((r,c),(r2,c2))

    while q:
        r, c = q.pop()
        cell = atlas[r][c]

        # close walls between cells that cannot join
        for i in range(4):
            if cell[i] is not None:
                continue
            dr, dc = NESW_RC[i]
            r2, c2 = r + dr, c + dc

            # (border walls are already closed)

            neighbor = atlas[r2][c2]

            # always in sync
            assert neighbor[(i + 2) % 4] is None

            # no early loop terminations
            if union_find.related((r,c), (r2, c2)):
                cell[i] = 0
                neighbor[(i + 2) % 4] = 0
                q.appendleft((r2, c2))

        # filling out
        cnt = Counter(cell)
        if cnt[None] == 0:
            continue
        if cnt[0] == 2: # enough 0s, fill out 1s
            for i in range(4):
                if cell[i] is not None:
                    continue

                dr, dc = NESW_RC[i]
                r2, c2 = r + dr, c + dc
                # might fire for last two cells...
                assert not union_find.related((r,c),(r2,c2))
                cell[i] = 1
                atlas[r2][c2][(i + 2) % 4] = 1
                union_find.union((r,c),(r2,c2))
                # enqueue modified cells
                q.appendleft((r2, c2))
        elif cnt[1] == 2: # enough 1s, fill out 0s
            # occurs because of adjacent cell getting 1s
            for i in range(4):
                if cell[i] is not None:
                    continue
                dr, dc = NESW_RC[i]
                r2, c2 = r + dr, c + dc
                cell[i] = 0
                atlas[r2][c2][(i + 2) % 4] = 0
                # enqueue modified cells
                q.appendleft((r2, c2))

    debug_print(f"{union_find.set_count=}")
    return atlas, union_find



def make_clumps(atlas:  list[list[list[int | None]]]):
    cliques: UnionFind[tuple[int, int]] = UnionFind()
    unparsed = unparse(atlas)
    for r, row in enumerate(unparsed):
        for c, ch in enumerate(row):
            if ch in ".?":
                cliques.add((r, c))
    for r, row in enumerate(unparsed[:-1]):
        for c, ch in enumerate(row[:-1]):
            if ch in ".?":
                if unparsed[r+1][c] in ".?":
                    cliques.union((r, c), (r+1,c))
                if unparsed[r][c+1] in ".?":
                    cliques.union((r,c),(r,c+1))
    return cliques.to_sets()

GOOD_TRACES = [
    (0, 1, 0, 1),
    (1, 0, 1, 0),
    (0, 1, 1, 0),
    (0, 0, 1, 1),
    (1, 1, 0, 0),
    (1, 0, 0, 1),
]

def can_fit(undecided: FrozenCell, option: SimpleCell):
    return all(a is None or a == b for a,b in zip(undecided, option))


def fill_map3(raw: str) -> Sequence[Sequence[FrozenCell | LiveCell]]:
    base_atlas, base_union_find = fill_map2(parse(raw))
    clumps = make_clumps(base_atlas)
    sequential = list(flatten(clumps))

    atlas = cast(list[list[FrozenCell]], [[tuple(l) for l in row] for row in base_atlas])
    union_find = UndoableUnionFind(base_union_find)

    # just dfs for now
    def recurse(try_idx: int) -> bool:
        if try_idx == len(sequential):
            return True
        r, c = sequential[try_idx]
        old_cell: FrozenCell = atlas[r][c]
        for filled_trace in GOOD_TRACES: # they're good dogs bront
            if not can_fit(old_cell, filled_trace):
                continue
            # TODO: check to see if it makes a single loop
            atlas[r][c] = filled_trace
            if recurse(try_idx+1):
                return True
        atlas[r][c] = old_cell
        return False

    recurse(0)
    return atlas

def part2a(raw: str) -> str:
    return "\n".join( "".join(line) for line in unparse(fill_map3(raw)))

def part2(raw: str) -> int:
    return calc_cost(unparse(fill_map3(raw)))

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

expected1b = """F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ"""

expected1 = 290521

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

test20 = test1

expected20a = """F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ"""

expected20 = 662985

test21 = test2

expected21a = """F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J"""

expected21 = 2663193


def main():
    raw = get_input(__file__)

    # test(part1a, test0, expected0a)
    # test(part1a, test1, expected1a)
    # test(part1a, test2, expected2a)
    #
    # test(part1, test0, expected0)
    # test(part1, test1, expected1)
    # test(part1, test2, expected2)
    # benchmark(part1, raw)

    # test(part2a, test20, expected20a)
    # test(part2a, test21, expected21a)

    test(part2, test20, expected20)
    test(part2, test21, expected21)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
