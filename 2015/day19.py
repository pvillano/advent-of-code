import heapq
from collections import defaultdict, deque
from math import inf

from utils import benchmark, get_day, debug_print

test = """e => H
e => O
H => HO
H => OH
O => HH

HOHOHO"""


def parse(raw: str):
    rules, start = raw.split("\n\n")
    rules_dict = defaultdict(list)
    for line in rules.splitlines():
        old, new = line.split(" => ")
        rules_dict[old].append(new)
    return rules_dict, start


def part1(raw: str):
    base: str
    rules, base = parse(raw)
    seen = set()
    for old, new_list in rules.items():
        old_idx = 0
        while (old_idx := base.find(old, old_idx)) != -1:
            for new in new_list:
                modified = base[:old_idx] + new + base[old_idx + len(old):]
                seen.add(modified)
            old_idx += 1
    return len(seen)


def part2(raw: str):
    rules, goal = parse(raw)

    new_rules = []
    for old, new_list in rules.items():
        for new in new_list:
            new_rules.append((new, old))
    new_rules = sorted(new_rules, key=lambda x: (len(x[1]) - len(x[0]), x))
    del rules
    dist = {goal: 0}
    needs_processing = {goal}
    q = [(len(goal), 0, goal)]  # minheap of (len(word), dist(word), word)
    best = inf
    while q:
        lenword, distword, word = heapq.heappop(q)
        if distword > dist[word]:
            # the intention of enqueueing this is no longer valid
            continue
        if word not in needs_processing:
            continue
        for old, new in new_rules:
            old_idx = 0
            while (old_idx := word.find(old, old_idx)) != -1:
                modified = word[:old_idx] + new + word[old_idx + len(old):]
                if modified == 'e':
                    if distword + 1 < best:
                        best = distword + 1
                        print(best)
                if modified not in dist:
                    dist[modified] = distword + 1
                    needs_processing.add(modified)
                    heapq.heappush(q, (len(modified), distword + 1, modified))
                elif dist[modified] > distword + 1:
                    dist[modified] = distword + 1
                    needs_processing.add(modified)
                    heapq.heappush(q, (len(modified), distword + 1, modified))
                old_idx += 1
        needs_processing.remove(word)


def main():
    raw = get_day(19, test)
    benchmark(part1, raw)
    raw = get_day(19, test, override=False)
    benchmark(part2, raw)
    raw = get_day(19, test, override=True)
    benchmark(part2, raw)
    #211 too low


if __name__ == "__main__":
    main()