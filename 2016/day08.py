import numpy as np

from utils import test, extract_ints, debug_print_grid, get_day, benchmark

test1 = """rect 3x2
rotate column x=1 by 1
rotate row y=0 by 4
rotate column x=1 by 1"""

expected1 = 6

test2 = test1
expected2 = None


def parse(raw: str):
    def it():
        for line in raw.splitlines():
            if line.startswith('rect'):
                yield 'rec', extract_ints(line)
            elif line.startswith('rotate column'):
                yield 'col', extract_ints(line)
            elif line.startswith('rotate row'):
                yield 'row', extract_ints(line)
            else:
                assert False, "excluded middle"

    return list(it())


def part1(raw: str):
    lines = parse(raw)
    screen = np.zeros((50, 50), dtype=bool)
    if raw == test1:
        screen = np.zeros((3, 7), dtype=bool)
    for op, coords in lines:
        match op:
            case 'rec':
                w, h = coords
                screen[0:h, 0:w] = True
            case 'col':
                col, offset = coords
                offset = (screen.shape[0] - offset) % screen.shape[0]
                screen[:, col] = np.concatenate([screen[offset:, col], screen[:offset, col]])
            case 'row':
                row, offset = coords
                offset = (screen.shape[1] - offset) % screen.shape[1]
                screen[row, :] = np.concatenate([screen[row, offset:], screen[row, :offset]])
    debug_print_grid(screen)
    return np.count_nonzero(screen)


def part2(raw: str):
    lines = parse(raw)
    screen = np.zeros((6, 50), dtype=bool)
    if raw == test1:
        screen = np.zeros((3, 7), dtype=bool)
    for op, coords in lines:
        match op:
            case 'rec':
                w, h = coords
                screen[0:h, 0:w] = True
            case 'col':
                col, offset = coords
                offset = (screen.shape[0] - offset) % screen.shape[0]
                screen[:, col] = np.concatenate([screen[offset:, col], screen[:offset, col]])
            case 'row':
                row, offset = coords
                offset = (screen.shape[1] - offset) % screen.shape[1]
                screen[row, :] = np.concatenate([screen[row, offset:], screen[row, :offset]])
    debug_print_grid(screen, override=True)
    return np.count_nonzero(screen)


def main():
    test(part1, test1, expected1)
    raw = get_day(8, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
