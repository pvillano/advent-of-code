from itertools import takewhile

from utils import benchmark, get_day, debug_print

test = """1
2
3
4
5
7
8
9
10
11"""


def parse(raw: str):
    return sorted(map(int, raw.splitlines()), reverse=True)


def part1(raw: str):
    packages = parse(raw)
    assert sum(packages) % 3 == 0
    target_weight = sum(packages) // 3
    target_count = [len(packages) // 3]
    start_over = [True]

    def rec(candidate_idx: int = 0, weights: tuple[int, ...] = (0, 0, 0), counts: tuple[int, ...] = (0, 0, 0),
            quant: int = 1):
        if candidate_idx == len(packages):
            assert len(set(weights)) == 1
            if counts[0] < target_count[0]:
                start_over[0] = True
                target_count[0] = counts[0]
                yield -1, -1
                return
            yield counts[0], quant
            return
        candidate_weight = packages[candidate_idx]

        for idx, (weight, count) in enumerate(zip(weights, counts)):
            if weight + candidate_weight <= target_weight:
                new_weights = list(weights)
                new_weights[idx] += candidate_weight
                new_weights = tuple(new_weights)

                new_counts = list(counts)
                new_counts[idx] += 1
                new_counts = tuple(new_counts)

                new_quant = quant
                if idx == 0:
                    new_quant *= candidate_weight
                    if count + 1 > target_count[0]:
                        continue
                yield from rec(candidate_idx + 1, new_weights, new_counts, new_quant)
                if start_over[0]:
                    return

    while start_over[0]:
        start_over[0] = False
        best = (len(packages),999)
        for latest in rec():
            if latest < best:
                print(f"{target_count=} {latest=}")
                best = latest


def part2(raw: str):
    packages = parse(raw)
    assert sum(packages) % 4 == 0
    target_weight = sum(packages) // 4
    target_count = [len(packages) // 4]
    start_over = [True]

    def rec(candidate_idx: int = 0, weights: tuple[int, ...] = (0, 0, 0,0), counts: tuple[int, ...] = (0, 0, 0,0),
            quant: int = 1):
        if candidate_idx == len(packages):
            assert len(set(weights)) == 1
            if counts[0] < target_count[0]:
                start_over[0] = True
                target_count[0] = counts[0]
                yield -1, -1
                return
            yield counts[0], quant
            return
        candidate_weight = packages[candidate_idx]

        for idx, (weight, count) in enumerate(zip(weights, counts)):
            if weight + candidate_weight <= target_weight:
                new_weights = list(weights)
                new_weights[idx] += candidate_weight
                new_weights = tuple(new_weights)

                new_counts = list(counts)
                new_counts[idx] += 1
                new_counts = tuple(new_counts)

                new_quant = quant
                if idx == 0:
                    new_quant *= candidate_weight
                    if count + 1 > target_count[0]:
                        continue
                yield from rec(candidate_idx + 1, new_weights, new_counts, new_quant)
                if start_over[0]:
                    return

    while start_over[0]:
        start_over[0] = False
        best = (len(packages),999)
        for latest in rec():
            if latest < best:
                print(f"{target_count=} {latest=}")
                best = latest


def main():
    raw = get_day(24, test, override=True)
    # benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
