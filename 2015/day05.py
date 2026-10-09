from collections import Counter

from utils import benchmark, get_day

test = """qjhvhtzxzqqjkmpb"""


def parse(raw: str):
    return raw.split("\n")


def part1(raw: str):
    lines = parse(raw)
    tot = 0
    for line in lines:
        vowel_count = 0
        for ch in line:
            if ch in "aeiou":
                vowel_count += 1
        if vowel_count < 3:
            continue

        has_doubles = False
        for a, b in zip(line, line[1:]):
            if a == b:
                has_doubles = True
                break
        if not has_doubles:
            continue
        has_unwanted = False
        for unwanted in "ab, cd, pq, xy".split(", "):
            if unwanted in line:
                has_unwanted = True
                break
        if not has_unwanted:
            tot += 1
    return tot


def part2(raw: str):
    lines = parse(raw)
    tot = 0
    for line in lines:
        has_pairs = False
        pair_counts = Counter(a + b for a,b in zip(line, line[1:]))
        for candidate, count in pair_counts.items():
            if count >= 2 and len(line.split(candidate)) > 2:
                has_pairs = True
                break
        if not has_pairs:
            continue
        has_doubles = False
        for a, b in zip(line, line[2:]):
            if a == b:
                has_doubles = True
                break
        if not has_doubles:
            continue
        tot += 1
    return tot


def main():
    raw = get_day(5, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
