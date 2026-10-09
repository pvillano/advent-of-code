from utils import benchmark, get_day

test = """^v^v^v^v^v"""


def parse(raw: str):
    return raw


offsets = {
    "^": (0, 1),
    "v": (0, -1),
    "<": (-1, 0),
    ">": (1, 0),
}


def part1(raw: str):
    x, y = 0, 0
    seen = {(x, y)}
    for ch in raw:
        x += offsets[ch][0]
        y += offsets[ch][1]
        seen.add((x,y))
    return len(seen)


def part2(raw: str):
    x, y = 0, 0
    seen = {(x, y)}
    for ch in raw[::2]:
        x += offsets[ch][0]
        y += offsets[ch][1]
        seen.add((x,y))
    x, y = 0, 0
    for ch in raw[1::2]:
        x += offsets[ch][0]
        y += offsets[ch][1]
        seen.add((x,y))
    return len(seen)


def main():
    raw = get_day(3, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
