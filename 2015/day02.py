from utils import benchmark, get_day

test = """2x3x4"""


def parse(raw: str):
    for line in raw.split("\n"):
        yield tuple(int(x) for x in line.split("x"))


def part1(raw: str):
    boxes = parse(raw)
    area = 0
    for l, w, h in boxes:
        area += 2 * l * w + 2 * w * h + 2 * h * l + min(l * w, w * h, h * l)
    return area


def part2(raw: str):
    boxes = parse(raw)
    tot = 0
    for l, w, h in boxes:
        tot += 2 * min(l + w, w + h, h + l)
        tot += l * w * h
    return tot


def main():
    raw = get_day(2, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
