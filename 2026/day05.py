from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate

# [*7] [*9] [bksp] [0->9] [/3] [1->9] [oct] [3] [5]

buttons = [
    lambda x: x,
    lambda x: x * 7,
    lambda x: x * 9,
    lambda x: x // 10,
    lambda x: int(str(x).replace("0","9")),
    lambda x: x // 3,
    lambda x: int(str(x).replace("1","9")),
    lambda x: int(f"{x:o}"),
    lambda x: x * 10 + 3,
    lambda x: x * 10 + 5,
]


@degenerate
def parse(raw: str):
    return buttons


def part1(raw: str):
    seen = set()
    for op1 in buttons:
        for op2 in buttons:
            for op3 in buttons:
                seen.add(op3(op2(op1(0))))
    return sum(seen)


def part2(raw: str):
    q = [0]
    seen = set()
    while q:
        k = q.pop()
        if k not in seen:
            seen.add(k)
            for op in buttons:
                k2 = op(k)
                if k2 > 9999:
                    continue
                if k2 not in seen:
                    q.append(k2)
    return sum(seen)

def main():
    raw = get_input(__file__)

    benchmark(part1, raw)

    benchmark(part2, raw)


if __name__ == "__main__":
    main()
