from collections import Counter

from utils import benchmark, get_day

test = """ghijklmn"""


def parse(raw: str):
    return raw


def has_pairs(line: str):
    candidates = Counter(a + b for a, b in zip(line, line[1:]) if a == b)
    if len(candidates) >= 2:
        return True
    for candidate, count in candidates.items():
        if count >= 2 and len(line.split(candidate)) > 2:
            return True
    return False


def has_increasing(line: list[int]):
    return any((a + 1 == b == c - 1) for a, b, c in zip(line, line[1:], line[2:]))


assert has_increasing([1, 2, 3])
assert not has_increasing([1, 2, 4])


def good(passnumber: list[int]):
    password = "".join(map(chr, passnumber))

    return has_pairs(password) and has_increasing(passnumber)


def part1(raw: str):
    bad_letters = list(map(ord, "iol"))
    password = list(map(ord, raw))

    for i in range(len(password)):
        if password[i] in bad_letters:
            password[i] += 1
    # invariant: password never contains i o or l

    while not good(password):
        password[-1] += 1
        if password[-1] in bad_letters:
            password[-1] += 1
        for i in reversed(range(1, len(password))):
            if password[i] > ord('z'):
                password[i] -= 26
                password[i - 1] += 1
                if password[i - 1] in bad_letters:
                    password[i - 1] += 1
        if password[0] > ord('z'):
            password[0] -= 26
            password = [ord('a')] + password
    return "".join(map(chr, password))


def part2(raw: str):
    p = part1(raw)
    p = list(map(ord, p))
    p[-1] += 1
    p = "".join(map(chr, p))
    return part1(p)


def main():
    raw = get_day(11, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
