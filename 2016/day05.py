from hashlib import md5
from itertools import count

from utils import benchmark, get_day, test, debug_print

test1 = """abc"""

expected1 = "18f47a30"

test2 = test1
expected2 = "05ace8e3"


def part1(raw: str):
    s = ""
    for i in count(1):
        cleartext = raw + str(i)
        ciphertext = md5(cleartext.encode("utf-8"), usedforsecurity=False).hexdigest()
        if ciphertext.startswith("00000"):
            s = s + ciphertext[5]
            if len(s) == 8:
                return s


def part2(raw: str):
    s = [""] * 8
    for i in count(1):
        cleartext = raw + str(i)
        ciphertext = md5(cleartext.encode("utf-8"), usedforsecurity=False).hexdigest()
        if ciphertext.startswith("00000") and '0' <= ciphertext[5] <= '7':
            pos = int(ciphertext[5])
            if not s[pos]:
                s[pos] = ciphertext[6]
                debug_print(s)
            if len("".join(s)) == 8:
                return "".join(s)


def main():
    test(part1, test1, expected1)
    raw = get_day(5, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
