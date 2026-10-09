from utils import benchmark, get_day, extract_ints

test = """"""


def parse(raw: str):
    return extract_ints(raw)


def part1(raw: str):
    # for row in range(1, 7):
    #     for col in range(1, 7):
    #         n = col + (row - 1)
    #         diff = row - 1
    #         idx = (n * (n + 1)) // 2 - diff
    #         cod = (20151125 * pow(252533, idx-1, 33554393)) % 33554393
    #         print(str(cod).rjust(10), end="")
    #     print()

    row, col = parse(raw)
    n = col + (row - 1)
    diff = row - 1
    idx = (n * (n + 1)) // 2 - diff
    cod = (20151125 * pow(252533, idx - 1, 33554393)) % 33554393
    return cod


def main():
    raw = get_day(25, test)
    benchmark(part1, raw)


if __name__ == "__main__":
    main()
