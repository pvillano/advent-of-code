from collections import defaultdict
from itertools import pairwise, permutations
from math import inf

from utils import benchmark, get_day
from utils.otqdm import otqdm

test = """London to Dublin = 464
London to Belfast = 518
Dublin to Belfast = 141"""


def parse(raw: str):
    graph = defaultdict(dict)
    for line in raw.split("\n"):
        c1, _, c2, _, dist = line.split(" ")
        dist = int(dist)
        graph[c1][c2] = dist
        graph[c2][c1] = dist
    return graph


def part1(raw: str):
    graph = parse(raw)
    d = inf
    for p in otqdm(permutations(graph.keys())):
        d = min(sum(graph[c1][c2] for c1, c2 in pairwise(p)), d)
    return d


def part2(raw: str):
    graph = parse(raw)
    d = 0
    for p in otqdm(permutations(graph.keys())):
        d = max(sum(graph[c1][c2] for c1, c2 in pairwise(p)), d)
    return d


def main():
    raw = get_day(9, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
