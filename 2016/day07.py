from itertools import chain

from utils import benchmark, get_day, test

test1 = """abba[mnop]qrst"""
expected1 = 1
test12 = """abcd[bddb]xyyx"""
expected12 = 0
test13 = """aaaa[qwer]tyui"""
expected13 = 0
test14 = """ioxxoj[asdfgh]zxcvbn"""
expected14 = 1

test21 = """aba[bab]xyz"""
expected21 = 1
test22 = """xyx[xyx]xyx"""
expected22 = 0
test23 = """aaa[kek]eke"""
expected23 = 1
test24 = """zazbz[bzb]cdb"""
expected24 = 1


def parse(raw: str):
    assert "brackets are matched"
    return [line.replace("]", "[").split("[") for line in raw.splitlines()]


def part1(raw: str):
    def abba(s: str):
        for a, b, c, d in zip(s, s[1:], s[2:], s[3:]):
            if a == d and b == c and a != b:
                return True
        return False

    tot = 0
    for line in parse(raw):
        if any(map(abba, line[::2])) and not any(map(abba, line[1::2])):
            tot += 1
    return tot


def part2(raw: str):
    def aba(s: str):
        for a, b, c in zip(s, s[1:], s[2:]):
            if a != b and a == c:
                yield a + b + c

    tot = 0
    for line in parse(raw):
        abas = set(chain.from_iterable(map(aba, line[::2])))
        babs = set(chain.from_iterable(map(aba, line[1::2])))
        baba = set(x[1] + x[0] + x[1] for x in babs)
        if abas & baba:
            tot += 1
    return tot


def main():
    test(part1, test1, expected1)
    test(part1, test12, expected12)
    test(part1, test13, expected13)
    test(part1, test14, expected14)
    raw = get_day(7, override=True)
    benchmark(part1, raw)
    test(part2, test21, expected21)
    test(part2, test22, expected22)
    test(part2, test23, expected23)
    test(part2, test24, expected24)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
