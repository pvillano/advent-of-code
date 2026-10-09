import json

from utils import benchmark, get_day, extract_ints

test = """{"d":"red","e":[1,2,3,4],"f":5}"""


def parse(raw: str):
    return raw.split("\n")


def part1(raw: str):
    return sum(extract_ints(raw))


def part2(raw: str):
    lines = json.loads(raw)

    def rec(l: dict | list | str | int):
        if isinstance(l, int):
            return l
        if isinstance(l, str):
            return 0
        if isinstance(l, list):
            return sum(map(rec, l))
        assert isinstance(l, dict)
        if "red" in l.values():
            return 0
        return sum(map(rec, l.values()))

    return rec(lines)


def main():
    raw = get_day(12, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
