from collections.abc import Sequence
from functools import cache
from itertools import count
from math import inf

from utils import benchmark, test
from utils.advent import get_input, DEBUG
from utils.grids import NESW_RC
from utils.printing import debug_print

type AdjMatrix = tuple[tuple[bool,bool,bool,bool],tuple[bool,bool,bool,bool],tuple[bool,bool,bool,bool],tuple[bool,bool,bool,bool]]


machine: dict[AdjMatrix, tuple[str,str,str]] = dict()
human = {
    ""  :    ("       ", "       ", "       "),
    "ne":    ("   │   ", "   └───", "       "),
    "ns":    ("   │   ", "   │   ", "   │   "),
    "nw":    ("   │   ", "───┘   ", "       "),
    "es":    ("       ", "   ┌───", "   │   "),
    "ew":    ("       ", "───────", "       "),
    "sw":    ("       ", "───┐   ", "   │   "),
    "nes":   ("   │   ", "   ├───", "   │   "),
    "new":   ("   │   ", "───┴───", "       "),
    "nsw":   ("   │   ", "───┤   ", "   │   "),
    "esw":   ("       ", "───┬───", "   │   "),
    "nesw":  ("   │   ", "───┼───", "   │   "),
    "ne sw": ("   └┐  ", "──┐ └──", "  └┐   "),
    "nw es": ("  ┌┘   ", "──┘ ┌──", "   ┌┘  "),
}

for k,v in human.items():
    sets = k.split()
    adj:list[list[bool]] = [[],[],[],[]]
    for i in range(4):
        for j in range(4):
            if i == j:
                adj[i].append(True)
                continue
            for s in sets:
                if "nesw"[i] in s and "nesw"[j] in s:
                    adj[i].append(True)
                    break
            else:
                adj[i].append(False)
    key = tuple(tuple(l) for l in adj)
    # debug_print(k, key, v)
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

def draw_recursive(room: Sequence[str], mundane_dict: dict[str, AdjMatrix]):
    binary_dict = {k: tuple(tuple(ch != inf for ch in row) for row in v) for k, v in mundane_dict.items()}
    for row in room:
        for i in range(3):
            line = "".join([machine[binary_dict[ch]][i] for ch in row])
            print(line)
    print()

@cache
def parse(raw: str):
    recursive_raw_dict: dict[str, Sequence[str]] = dict()
    mundane_dict: dict[str, AdjMatrix] = dict()
    for room in raw.split("\n\n\n"):
        name, recursive, mundane = room.split("\n\n")
        name = name.removeprefix('Room "').removesuffix('":')
        recursive_raw_dict[name] = rec_lines = recursive.splitlines()
        width = len(rec_lines)
        mundane_dict[name] = parse_mundane(mundane.splitlines())
    return recursive_raw_dict, mundane_dict, width


def part1(raw: str):
    # TODO: we assume there are no loops
    recursive_raw_dict, mundane_dict, width = parse(raw)


    atlas = recursive_raw_dict["T"]
    if DEBUG:
        draw_recursive(atlas, mundane_dict)
    start_rc = (width//2, 0)
    end_rc = (width//2, width-1)

    debug_print(f"{start_rc=} {end_rc=}")

    def recurse(r: int, c: int, enter_side: int) -> int | float:
        adj_row = mundane_dict[atlas[r][c]][enter_side]
        best = inf
        if (r,c) == end_rc:
            debug_print("final passage:", adj_row[1])
            return adj_row[1] - 1 # overcharged on the first step?
        for exit_side, (dr, dc) in enumerate(NESW_RC):
            if exit_side == enter_side:
                continue
            if adj_row[exit_side] == inf:
                continue
            r2, c2, side2 = r+dr, c+dc, (exit_side + 2) % 4
            if not (0 <= r2 < width and 0 <= c2 < width):
                continue
            d_traveled = adj_row[exit_side]
            v = recurse(r2, c2, side2)
            if v < inf:
                debug_print(f"{(r,c)=} {(r2,c2)=}, {d_traveled=}")
                return v + d_traveled
        return best


    return recurse(*start_rc, 3)


@cache
def parse_recursive(raw: str, room_id: str, depth: int) -> AdjMatrix:
    recursive_raw_dict, mundane_dict, width = parse(raw)
    if depth == 0:
        return mundane_dict[room_id]
    atlas = recursive_raw_dict[room_id]

    door_rc_list = (
        (0, width // 2),
        (width // 2, width - 1), # East
        (width - 1, width // 2),
        (width // 2, 0), # west
    )

    adj_mat = [[inf] * 4 for _ in range(4)]

    row_in_progress = [inf, inf, inf, inf]

    def recurse(r: int, c: int, enter_side: int, d_traveled):
        adj_row = parse_recursive(raw, atlas[r][c], depth - 1)[enter_side]
        if (r, c) in door_rc_list:
            out_side = door_rc_list.index((r, c))
            row_in_progress[out_side] = d_traveled + adj_row[out_side]
        for exit_side, (dr, dc) in enumerate(NESW_RC):
            if exit_side == enter_side:
                continue
            if adj_row[exit_side] == inf:
                continue
            r2, c2, side2 = r + dr, c + dc, (exit_side + 2) % 4
            if not (0 <= r2 < width and 0 <= c2 < width):
                continue
            recurse(r2, c2, side2, d_traveled + adj_row[exit_side])

    for enter_side, (start_r, start_c) in enumerate(door_rc_list):
        row_in_progress = [inf, inf, inf, inf]
        recurse(start_r, start_c, enter_side, 0)
        adj_mat[enter_side] = row_in_progress
    return tuple(tuple(row) for row in adj_mat)




def part2(raw: str):
    return parse_recursive(raw, 'T', 9)[3][1] - 1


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
