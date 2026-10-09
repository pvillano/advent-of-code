from utils import benchmark, get_day

test = '''""
"abc"
"aaa\\"aaa"
"\\x27"'''


def parse(raw: str):
    return raw.split("\n")


def part1(raw: str):
    lines = parse(raw)
    return sum(len(line) - len(eval(line)) for line in lines)


def part2(raw: str):
    lines = parse(raw)

    def it():
        for line in lines:
            l2 = line.replace('"', 'XX').replace('\\', 'XX')
            yield len(l2) + 2 - len(line)

    return sum(it())


def main():
    raw = get_day(8, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
