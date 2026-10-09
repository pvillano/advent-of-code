from collections import deque

from utils import benchmark, get_day, test

test1 = """10"""
expected1 = 11


class Grid:
    favorite_number: int

    def __init__(self, favorite_number: int):
        self.favorite_number = favorite_number

    def __getitem__(self, item):
        x, y = item
        v = x * x + 3 * x + 2 * x * y + y + y * y + self.favorite_number
        return v.bit_count() % 2 == 1


def parse(raw: str):
    return Grid(int(raw))


def part1(raw: str):
    goal = (7, 4) if raw == test1 else (31, 39)
    grid = parse(raw)
    # for y in range(10):
    #     for x in range(10):
    #         debug_print(".#"[int(grid[(x,y)])], end="")
    #     debug_print()

    assert grid[(1, 1)] == False

    distances: dict[tuple[int, int], int] = {(1, 1): 0}
    q = deque([(1, 1)])
    while q:
        x, y = q.popleft()
        d_prev = distances[(x, y)]
        if (x, y) == goal:
            # debug_print_sparse_grid(distances)
            return d_prev
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            xx, yy = x + dx, y + dy
            if xx < 0 or yy < 0 or grid[(xx, yy)] or (xx, yy) in distances:
                continue
            distances[(xx, yy)] = d_prev + 1
            q.append((xx, yy))


def part2(raw: str):
    grid = parse(raw)

    assert grid[(1, 1)] == False

    distances: dict[tuple[int, int], int] = {(1, 1): 0}
    q = deque([(1, 1)])
    while q:
        x, y = q.popleft()
        d_prev = distances[(x, y)]
        if d_prev == 50:
            continue
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            xx, yy = x + dx, y + dy
            if xx < 0 or yy < 0 or grid[(xx, yy)] or (xx, yy) in distances:
                continue
            distances[(xx, yy)] = d_prev + 1
            q.append((xx, yy))
    return len(distances)


def main():
    test(part1, test1, expected1)
    raw = get_day(13, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
