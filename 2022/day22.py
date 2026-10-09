from utils import get_day, benchmark

test = """        ...#
        .#..
        #...
        ....
...#.......#
........#...
..#....#....
..........#.
        ...#....
        .....#..
        .#......
        ......#.

10R5L5R10L4R5L5"""


def parse() -> tuple[list[str], list[str]]:
    raw = get_day(22, test)
    atlas, path = raw.split("\n\n")
    atlas = atlas.splitlines()
    width = max(len(row) for row in atlas)
    atlas = [row.ljust(width) for row in atlas]
    path = path.replace("R", " R ").replace("L", " L ").split(" ")
    return atlas, path


def part1():
    eswn_rc = ((0, 1), (1, 0), (0, -1), (-1, 0))
    atlas, path = parse()
    facing = 0
    r = 0
    c = atlas[0].find('.')
    for token in path:
        if token == 'R':
            facing = (facing + 1) % 4
            continue
        if token == 'L':
            facing = (facing - 1) % 4
            continue

        distance = int(token)
        for i in range(distance):
            nr = r + eswn_rc[facing][0]
            nc = c + eswn_rc[facing][1]
            oob = nr not in range(len(atlas)) or nc not in range(len(atlas[0]))
            if oob or atlas[nr][nc] == " ":
                if eswn_rc[facing][0] == 1:
                    col = "".join(row[nc] for row in atlas)
                    nr = min(x for x in [col.find("."), col.find("#")] if x != -1)
                elif eswn_rc[facing][0] == -1:
                    col = "".join(row[nc] for row in atlas)
                    nr = max(col.rfind("."), col.rfind("#"))
                elif eswn_rc[facing][1] == 1:
                    nc = min(x for x in [atlas[nr].find("."), atlas[nr].find("#")] if x != -1)
                else:
                    nc = max(atlas[nr].rfind("."), atlas[nr].rfind("#"))
            if atlas[nr][nc] == "#":
                break
            r, c = nr, nc
    return 1000 * (r+1) + 4 * (c+1) + facing


def part2():
    pass


if __name__ == "__main__":
    benchmark(part1)
    benchmark(part2)
