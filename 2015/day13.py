from collections import defaultdict
from itertools import permutations
from math import inf

from utils import benchmark, get_day

test = """Alice would gain 54 happiness units by sitting next to Bob.
Alice would lose 79 happiness units by sitting next to Carol.
Alice would lose 2 happiness units by sitting next to David.
Bob would gain 83 happiness units by sitting next to Alice.
Bob would lose 7 happiness units by sitting next to Carol.
Bob would lose 63 happiness units by sitting next to David.
Carol would lose 62 happiness units by sitting next to Alice.
Carol would gain 60 happiness units by sitting next to Bob.
Carol would gain 55 happiness units by sitting next to David.
David would gain 46 happiness units by sitting next to Alice.
David would lose 7 happiness units by sitting next to Bob.
David would gain 41 happiness units by sitting next to Carol."""


def parse(raw: str):
    lines = raw.split("\n")
    mapping = defaultdict(dict)
    for line in lines:
        line = line.replace("gain ", "").replace("lose ", "-")
        name1, rest = line.split(" would ")
        value, rest = rest.split(" happiness units by sitting next to ")
        value = int(value)
        name2 = rest.removesuffix(".")
        mapping[name1][name2] = value
    return mapping


def part1(raw: str):
    mapping = parse(raw)
    n = len(mapping)
    # TODO: takes n times as long as necessary
    best_happiness = -inf
    for seating_order in permutations(mapping.keys()):
        happiness = 0
        for i in range(n):
            i2 = (i + 1) % n
            happiness += mapping[seating_order[i]][seating_order[i2]]
            happiness += mapping[seating_order[i2]][seating_order[i]]
        best_happiness = max(happiness, best_happiness)
    return best_happiness


def part2(raw: str):
    mapping = parse(raw)
    n = len(mapping)
    best_happiness = -inf
    for seating_order in permutations(mapping.keys()):
        happiness = 0
        for i in range(n - 1):
            i2 = (i + 1)
            happiness += mapping[seating_order[i]][seating_order[i2]]
            happiness += mapping[seating_order[i2]][seating_order[i]]
        best_happiness = max(happiness, best_happiness)
    return best_happiness


def main():
    raw = get_day(13, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
