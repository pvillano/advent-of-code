import numpy as np

from utils import benchmark, get_day, extract_ints

test = """Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3"""


def parse(raw: str):
    return list(extract_ints(line) for line in raw.split("\n"))


def rangrang(end, count):
    """yields every list of count positive ints that sum to end"""
    if count == 0:
        return []
    if count == 1:
        yield [end]
        return
    for mine in range(end + 1):
        remaining = end - mine
        for tail in rangrang(remaining, count - 1):
            tail.append(mine)
            yield tail


def part1(raw: str):
    f = np.array(parse(raw))[:, :-1].transpose()

    def candidates():
        for allocation in rangrang(100, f.shape[1]):
            point_vec = f.dot(allocation)
            if np.all(point_vec > 0):
                yield np.prod(point_vec)

    return max(candidates())


def part2(raw: str):
    f = np.array(parse(raw)).transpose()

    def candidates():
        for allocation in rangrang(100, f.shape[1]):
            point_vec = f.dot(allocation)
            if point_vec[-1] == 500 and np.all(point_vec > 0):
                yield np.prod(point_vec[:-1])

    return max(candidates())


def main():
    raw = get_day(15, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
