import numpy as np
from scipy.signal import convolve2d

from utils import benchmark, get_day, DEBUG

test = """.#.#.#
...##.
#....#
..#...
#.#..#
####.."""


def parse(raw: str):
    return np.array([[x == "#" for x in line] for line in raw.split("\n")])


kernel = np.array(
    [[1, 1, 1],
     [1, 0, 1],
     [1, 1, 1]]
)


def part1(raw: str):
    grid = parse(raw)
    n_steps = 4 if DEBUG else 100
    for _ in range(n_steps):
        live_neighbours = convolve2d(grid, kernel, mode='same', boundary="fill")
        two_to_three = np.logical_and(2 <= live_neighbours, live_neighbours <= 3)
        stays_on = np.logical_and(grid, two_to_three)
        turns_on = np.logical_and(np.logical_not(grid), live_neighbours == 3)
        grid = np.logical_or(stays_on, turns_on)
    return np.sum(grid)


def part2(raw: str):
    grid = parse(raw)
    grid[0,0] = True
    grid[0,-1] = True
    grid[-1,0] = True
    grid[-1,-1] = True
    n_steps = 5 if DEBUG else 100
    for _ in range(n_steps):
        live_neighbours = convolve2d(grid, kernel, mode='same', boundary="fill")
        two_to_three = np.logical_and(2 <= live_neighbours, live_neighbours <= 3)
        stays_on = np.logical_and(grid, two_to_three)
        turns_on = np.logical_and(np.logical_not(grid), live_neighbours == 3)
        grid = np.logical_or(stays_on, turns_on)
        grid[0,0] = True
        grid[0,-1] = True
        grid[-1,0] = True
        grid[-1,-1] = True
    return np.sum(grid)


def main():
    raw = get_day(18, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
