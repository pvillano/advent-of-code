from collections.abc import Sequence
from itertools import count
from math import inf
from typing import Literal

from utils import benchmark, test
from utils.advent import get_input
from utils.grids import NESW_RC
from utils.printing import debug_print

type AdjMatrix = tuple[tuple[bool,bool,bool,bool],tuple[bool,bool,bool,bool],tuple[bool,bool,bool,bool],tuple[bool,bool,bool,bool]]

human = {
    ""  : " ",
    "ne": "└",
    "ns": "│",
    "nw": "┘",
    "es": "┌",
    "ew": "─",
    "sw": "┐",
    "nes": "├",
    "new": "┴",
    "nsw": "┤",
    "esw": "┬",
    "ne sw": "🮩",
    "nw es": "🮨",
    "nesw": "┼",
}

machine: dict[AdjMatrix, str] = dict()

for k,v in human.items():
    sets = k.split()
    adj:list[list[bool]] = [[],[],[],[]]
    for i in range(4):
        for j in range(4):
            if i == j:
                adj[i].append(True)
                break
            for s in sets:
                if "nesw"[i] in s and "nesw"[j] in s:
                    adj[i].append(True)
                    break
                adj[i].append(False)
            else:
                adj[i].append(False)
    key = tuple(tuple(l) for l in adj)
    debug_print(k, key, v)
    machine[key] = v


def parse_mundane(room: Sequence[str]) -> AdjMatrix:
    # guaranteed square
    # guaranteed each room has one exit per side centered
    width = len(room)
    mid = width//2
    starters = ((0,mid),(mid,len(room)-1),(len(room)-1,mid),(mid,0))
    starter_to_idx = {pair: idx for idx, pair in enumerate(starters)}
    whole_matrix = []
    for starter_idx, starter in enumerate(starters):
        atlas:list[list[str]] = [list(row) for row in room]
        q = [starter]
        assert atlas[starter[0]][starter[1]] == '.'
        matrix_row = [inf,inf,inf,inf]
        # flood fill atlas
        for d_traveled in count(1): # taking this path in the real problem adds x steps
            if not q:
                break
            next_q = []
            for rc in q:
                # invariant: r, c in range
                r, c = rc
                if atlas[r][c] == '#':
                    continue
                # invariant: rc unexplored
                if rc in starter_to_idx:
                    matrix_row[starter_to_idx[rc]] = d_traveled

                for dr, dc in NESW_RC:
                    r2, c2 = r + dr, c + dc
                    if not (0 <= r2 < width and 0 <= c2 < width): continue
                    if atlas[r2][c2] != ".": continue
                    next_q.append((r2,c2))
                # rc now completely explored
                atlas[r][c] = '#'
            q = next_q
        whole_matrix.append(tuple(matrix_row))

    return tuple(whole_matrix)

def draw_recursive():
    # TODO: this is my next task, I think
    pass

def parse_recursive(room: Sequence[str], mundane_dict: dict[str, AdjMatrix]):
    # assume but check that the resultant can only be entered from the top center
    pass


def parse(raw: str):
    recursive_raw_dict: dict[str, Sequence[str]] = dict()
    mundane_dict: dict[str, AdjMatrix] = dict()
    for room in raw.split("\n\n\n"):
        name, recursive, mundane = room.split("\n\n")
        name = name.removeprefix('Room "').removesuffix('":')
        recursive_raw_dict[name] = recursive.splitlines()
        mundane_dict[name] = parse_mundane(mundane.splitlines())



def part1(raw: str):
    parse(raw)


def part2(raw: str):
    parse(raw)


test1 = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

expected1 = 40

test2 = test1
expected2 = 19472200


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
