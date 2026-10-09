from collections import Counter

from utils import benchmark, get_day, test, extract_ints

test1 = """aaaaa-bbb-z-y-x-123[abxyz]
a-b-c-d-e-f-g-h-987[abcde]
not-a-real-room-404[oarel]
totally-real-room-200[decoy]"""

expected1 = 1514

test2 = test1
expected2 = None


def parse1(raw: str):
    l = []
    for line in raw.splitlines():
        sector = -extract_ints(line)[0]
        name, checksum = line.split(str(sector))
        name = name.replace("-", " ")
        checksum = checksum[1:-1]
        l.append((name, sector, checksum))
    return l


def part1(raw: str):
    parsed = parse1(raw)
    tot = 0
    for name, sector, checksum in parsed:
        counts = Counter(name)
        del counts[" "]
        ordered_pairs = sorted((-cnt, ch) for ch, cnt in counts.items())
        check2 = "".join(ch for nt, ch in ordered_pairs)[:5]
        if check2 == checksum:
            tot += sector
    return tot


def shift(ch, x):
    if ch == ' ':
        return ch
    return chr((ord(ch) - ord('a') + x) % 26 + ord('a'))


def part2(raw: str):
    parsed = parse1(raw)
    for name, sector, checksum in parsed:
        name = "".join(shift(ch, sector) for ch in name)
        if "northpole object storage" in name:
            return sector

def main():
    test(part1, test1, expected1)
    raw = get_day(4, override=True)
    benchmark(part1, raw)
    # test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
