import numpy as np

from utils import benchmark, get_day, extract_ints

test = """turn on 0,0 through 999,999"""


def parse(raw: str):
    def it():
        for line in raw.split("\n"):
            x1, y1, x2, y2 = extract_ints(line)
            if line.startswith("tog"):
                yield "toggle", x1, y1, x2, y2
            else:
                yield line.split(' ')[1], x1, y1, x2, y2

    return tuple(it())


def part1(raw: str):
    lines = parse(raw)
    grid = np.zeros((1000, 1000))
    for action, x1, y1, x2, y2 in lines:
        match action:
            case "on":
                grid[x1:x2 + 1, y1:y2 + 1] = 1
            case "off":
                grid[x1:x2 + 1, y1:y2 + 1] = 0
            case "toggle":
                grid[x1:x2 + 1, y1:y2 + 1] = 1 - grid[x1:x2 + 1, y1:y2 + 1]
    return grid.sum()


def part2(raw: str):
    lines = parse(raw)
    grid = np.zeros((1000, 1000))
    for action, x1, y1, x2, y2 in lines:
        match action:
            case "on":
                grid[x1:x2 + 1, y1:y2 + 1] += 1
            case "off":
                grid[x1:x2 + 1, y1:y2 + 1] -= 1
                grid *= grid > 0
            case "toggle":
                grid[x1:x2 + 1, y1:y2 + 1] += 2
    return grid.sum()


def main():
    raw = get_day(6, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
