from collections import deque, Counter
from collections.abc import Collection, Sequence
from random import random
from typing import cast

from utils import benchmark, test
from utils.UnionFind import UnionFindBase, UnionFind, UndoableUnionFind
from utils.advent import get_input, DEBUG
from utils.itertools2 import degenerate, flatten
from utils.grids import NESW_RC
from utils.printing import debug_print

SimpleCell = tuple[int, int, int, int] | tuple[None, None, None, None]
FrozenCell = tuple[int | None, int | None, int | None, int | None,]
LiveCell = list[int | None]
FrozenAtlas = tuple[tuple[FrozenCell]]
UncertainAtlas = list[list[list[int | None]]]


traces = {
    #  : (N, E, S, W),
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

def debug_connected_consistently(atlas: Sequence[Sequence[FrozenCell | LiveCell]], union_find: UnionFindBase):
    if not DEBUG:
        return
    for r, row in enumerate(atlas[:-1]):
        for c, cell in enumerate(row[:-1]):
            for idx, dr, dc in ((1, 0, 1), (2, 1, 0)):
                r2, c2 = r + dr, c + dc
                neighbor = atlas[r2][c2]
                assert cell[idx] == neighbor[(idx+2)%4]
                # handle "#" not in union_find
                if tuple(cell) == (0,0,0,0) or tuple(neighbor) == (0,0,0,0):
                    continue
                if cell[idx] == 1:
                    assert union_find.related((r,c), (r2,c2))


def fill_map2(_atlas: list[list[FrozenCell]]) -> tuple[UncertainAtlas, UnionFind[tuple[int, int]]]:
    atlas = [[list(cell) for cell in row] for row in _atlas]
    height = len(atlas)
    width = len(atlas[0])
    q: deque[tuple[int, int]] = deque()

    union_find: UnionFind[tuple[int, int]] = UnionFind()

    # seed queue and union-find
    for r in range(height):
        for c in range(width):
            if _atlas[r][c] != traces['#']:
                q.appendleft((r, c))
                union_find.add((r,c))

    print("before fill_map2")
    print_map_color(atlas, union_find)
    # from problem description cells are not connected consistently
    # debug_connected_consistently(atlas, union_find)

    # initial dual normalization and unioning
    # cells may be . # or full
    # each cell PULLS from neighbors and border
    for r in range(height):
        for c in range(width):
            cell = atlas[r][c]
            for i in range(4):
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

    print("after initial filling")
    print_map_color(atlas, union_find)
    debug_connected_consistently(atlas, union_find)
    while q:
        # debug_connected_consistently(atlas, union_find)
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
            # i.e. neighbor is not directly attached
            # if not attached, but still related, no attach again
            if union_find.related((r,c), (r2, c2)):
                if union_find.set_count > 1:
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
                assert union_find.set_count == 1 or not union_find.related((r,c),(r2,c2))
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
        assert cnt[0] <= 2 and cnt[1] <= 2

    debug_print(f"{union_find.set_count=}")
    return atlas, union_find

def print_map_color(atlas: Sequence[Sequence[FrozenCell | list[int | None]]], union_find: UnionFindBase[tuple[int,int]]):
    unparsed = unparse(atlas)
    cliques = union_find.to_sets()
    color_atlas = [[((0,0,0),(64,64,64))] * len(unparsed[0]) for _ in unparsed]
    for color_idx, rc_set in enumerate(cliques):
        if len(rc_set) == 1:
            r,c = next(iter(rc_set))
            if unparsed[r][c] == '#':
                color_atlas[r][c] = ((0,0,0),(64,64,64))
            elif unparsed[r][c] == '.':
                color_atlas[r][c] = ((192,192,192),(255,255,255))
            continue
        bg = tuple(int(random() * 128) for _ in range(3))
        fg = tuple((x+64) for x in bg)

        fgbg = (fg, bg)
        for r,c in rc_set:
            color_atlas[r][c] = fgbg
    ansi = ""
    print(ansi)
    for row_ch, row_color in zip(unparsed, color_atlas):
        print(ansi, end="")
        for ch, (fg, bg) in zip(row_ch, row_color):
            newer = f"\033[38;2;{";".join(str(x) for x in fg)};48;2;{";".join(str(x) for x in bg)}m"
            if ansi != newer:
                print(newer, end="")
                ansi = newer
            print(ch, end="")
        print("\033[39m\033[49m")
    print()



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

def can_overlay(undecided: FrozenCell, option: SimpleCell):
    return all(a is None or a == b for a,b in zip(undecided, option))

def fill_map3(raw: str) -> Sequence[Sequence[FrozenCell | LiveCell]]:
    atlas, base_union_find = fill_map2(parse(raw))
    clumps = make_clumps(atlas)
    sequential = flatten(clumps)
    decisions = list(flatten([(r,c,i) for i, ch in tuple(enumerate(atlas[r][c]))[1:3] if ch is None] for r,c in sequential))

    union_find = UndoableUnionFind(base_union_find)

    print("before recursive filling")
    print_map_color(atlas, union_find)
    debug_connected_consistently(atlas, union_find)
    def recurse(decision_no: int) -> bool:
        if decision_no == len(decisions):
            return True
        r,c,i = decisions[decision_no]
        dr, dc = NESW_RC[i]
        r2, c2 = r + dr, c + dc
        cell = atlas[r][c]
        neighbor = atlas[r2][c2]
        assert cell[i] is None
        assert neighbor[(i+2)%4] is None
        # can add another wall
        if sum(1 for d in cell if d == 0) < 2 and sum(1 for d in neighbor if d == 0) < 2:
            cell[i] = 0
            neighbor[(i+2)%4] = 0
            if recurse(decision_no + 1):
                return True
            cell[i] = None
            neighbor[(i+2)%4] = None
        # can add another link
        if sum(1 for d in cell if d == 1) < 2 and sum(1 for d in neighbor if d == 1) < 2:
            if not union_find.related((r,c), (r2, c2)):
                cell[i] = 1
                neighbor[(i+2)%4] = 1
                union_find.union((r,c),(r2,c2))
                if recurse(decision_no + 1):
                    return True
                cell[i] = None
                neighbor[(i+2)%4] = None
                union_find.undo()
            elif union_find.set_count == 1:
                cell[i] = 1
                neighbor[(i+2)%4] = 1
                return True
        return False

    v = recurse(0)
    print("after final filling")
    print_map_color(atlas, union_find)
    debug_connected_consistently(atlas, union_find)
    assert v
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
