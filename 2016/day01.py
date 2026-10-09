from utils import benchmark, get_day, test

from utils.grids import ESWN_RC

test1 = """R5, L5, R5, R3"""

expected1 = 12

test2 = """R8, R4, R4, R8"""
expected2 = 4


def parse(raw: str):
    to_offset = {"L": -1, "R": 1}
    l = []
    for token in raw.split(", "):
        l.append((to_offset[token[0]], int(token[1:])))
    return l


def part1(raw: str):
    x, y = 0, 0
    direction = 0
    for turn, distance in parse(raw):
        direction = (direction + turn) % 4
        x += ESWN_RC[direction][0] * distance
        y += ESWN_RC[direction][1] * distance
    return abs(x) + abs(y)


def part2(raw: str):
    x, y = 0, 0
    direction = 0
    seen = set()
    for turn, distance in parse(raw):
        direction = (direction + turn) % 4
        for _ in range(distance):
            x += ESWN_RC[direction][0]
            y += ESWN_RC[direction][1]
            if (x,y) in seen:
                return abs(x) + abs(y)
            seen.add((x,y))


def main():
    test(part1, test1, expected1)
    raw = get_day(1, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
