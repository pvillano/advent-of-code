from hashlib import md5
from itertools import count

from utils import benchmark, get_day
from utils.otqdm import otqdm

test = """abcdef"""


def part1(raw: str):
    for i in count(1):
        cleartext = raw + str(i)
        if md5(cleartext.encode("utf-8"), usedforsecurity=False).hexdigest().startswith("00000"):
            return i


def part2(raw: str):
    for i in count(1):
        cleartext = raw + str(i)
        if md5(cleartext.encode("utf-8"), usedforsecurity=False).hexdigest().startswith("000000"):
            return i


def main():
    raw = get_day(4, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
