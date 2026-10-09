from utils import benchmark, get_day, test, extract_ints

test11 = """ADVENT"""
expected11 = 6
test12 = """A(1x5)BC"""
expected12 = 7
test13 = """(3x3)XYZ"""
expected13 = 9
test14 = """A(2x2)BCD(2x2)EFG"""
expected14 = 11
test15 = """(6x1)(1x3)A"""
expected15 = 6
test16 = """X(8x2)(3x3)ABCY"""
expected16 = 18

test21 = test13
expected21 = expected13
test22 = "(27x12)(20x12)(13x14)(7x10)(1x12)A"
expected22 = 241920
test23 = "(25x3)(3x3)ABC(2x3)XY(5x2)PQRSTX(18x9)(3x2)TWO(5x7)SEVEN"
expected23 = 445


def parse(raw: str):
    return raw.splitlines()


def part1(raw: str):
    cursor = 0
    s = 0
    while cursor < len(raw):
        next_open = raw.find('(', cursor)
        if next_open == -1:
            return s + len(raw) - cursor
        s += next_open - cursor
        next_close = raw.find(')', next_open)
        length, repetitions = extract_ints(raw[next_open:next_close])
        s += length * (repetitions)
        cursor = next_close + 1 + length
    return s


def part2(raw: str):
    def decompress(line):
        cursor = 0
        s = 0
        while cursor < len(line):
            next_open = line.find('(', cursor)
            if next_open == -1:
                return s + len(line) - cursor
            s += next_open - cursor
            next_close = line.find(')', next_open)
            length, repetitions = extract_ints(line[next_open:next_close])
            s += repetitions * decompress(line[next_close + 1:next_close + 1 + length])

            cursor = next_close + 1 + length
        return s

    return decompress(raw)


def main():
    test(part1, test11, expected11)
    test(part1, test12, expected12)
    test(part1, test13, expected13)
    test(part1, test14, expected14)
    test(part1, test15, expected15)
    test(part1, test16, expected16)
    raw = get_day(9, override=True)
    benchmark(part1, raw)
    test(part2, test21, expected21)
    test(part2, test22, expected22)
    test(part2, test23, expected23)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
