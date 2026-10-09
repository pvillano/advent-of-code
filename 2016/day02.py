from utils import benchmark, get_day, test
from utils.glsl import clamp

test1 = """ULL
RRDDD
LURDL
UUUUD
"""

expected1 = 1985

test2 = test1
expected2 = "5DB3"


def parse(raw: str):
    return raw.splitlines()


def part1(raw: str):
    digits = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    ans = 0
    r, c = 1, 1
    for line in parse(raw):
        for udlr in line:
            match udlr:
                case "U":
                    r -= 1
                case "D":
                    r += 1
                case "L":
                    c -= 1
                case "R":
                    c += 1
                case _:
                    assert False
            r = clamp(r, 0, 2)
            c = clamp(c, 0, 2)
        ans = ans * 10 + digits[r][c]
    return ans


keypad2 = """    1           
  2 3 4             
5 6 7 8 9             
  A B C             
    D             
"""


def part2(raw: str):
    keypad = [line[::2] for line in keypad2.splitlines()]
    ans = ""
    r, c = 2, 0
    for line in parse(raw):
        for udlr in line:
            old = r, c
            match udlr:
                case "U":
                    r -= 1
                case "D":
                    r += 1
                case "L":
                    c -= 1
                case "R":
                    c += 1
            r = clamp(r, 0, 4)
            c = clamp(c, 0, 4)
            if keypad[r][c] == " ":
                r, c = old
        ans += keypad[r][c]
    return ans


def main():
    test(part1, test1, expected1)
    raw = get_day(2, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
