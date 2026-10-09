from utils import benchmark, get_day, DEBUG

test = """20
15
10
5
5"""


def parse(raw: str):
    return sorted(map(int, raw.split("\n")))


raw = get_day(17, test)
space_needed = 25 if DEBUG else 150
sizes = tuple(reversed(parse(raw)))


def recurse(rem_space_needed=space_needed, starting_container=0):
    if rem_space_needed == 0:
        yield []
        return
    if starting_container == len(sizes):
        return

    my_size = sizes[starting_container]
    if rem_space_needed >= my_size:
        for tail in recurse(rem_space_needed - my_size, starting_container + 1):
            tail.append(my_size)
            yield tail
    yield from recurse(rem_space_needed, starting_container + 1)


def part1(raw: str):
    return sum(1 for _ in recurse())


def part2(raw: str):
    min_count = min(len(x) for x in recurse())
    return sum(1 for x in recurse() if len(x) == min_count)


def main():
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
