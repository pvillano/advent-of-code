from collections.abc import Sequence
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
    atlas = [list(row) for row in room]
    width = len(atlas)
    mid = width//2
    starters = ((0,mid),(mid,len(atlas)-1),(len(atlas)-1,mid),(mid,0))
    for idx, starter in enumerate(starters):
        q = [starter]
        base_ch = 'nesw'[idx]
        if atlas[starter[0]][starter[1]] != '.':
            continue
        atlas[starter[0]][starter[1]] = base_ch
        while q:
            r, c = q.pop()
            for dr, dc in NESW_RC:
                r2, c2 = r + dr, c + dc
                if not (0 <= r2 < width and 0 <= c2 < width):
                    continue
                if atlas[r2][c2] != ".":
                    continue
                atlas[r2][c2] = base_ch
                q.append((r2,c2))
    # debug_print("\n".join("".join(row) for row in atlas))
    # debug_print()
    raw_key = [[],[],[],[]]
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            r,c = starters[i]
            r2, c2 = starters[j]
            if atlas[r][c] == atlas[r2][c2]:
                raw_key[i].append(True)
            else:
                raw_key[i].append(False)
    return tuple(tuple(rk) for rk in raw_key)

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
