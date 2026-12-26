from typing import Callable

from tqdm import tqdm

from utils import benchmark, test
from utils.advent import get_input, DEBUG
from utils.itertools2 import degenerate
from utils.otqdm import otqdm
from utils.printing import debug_print


@degenerate
def parse(raw: str):
    true = lambda x: True
    for line in raw.splitlines():
        yield



def part1(raw: str):
    acc = 2026
    for line in raw.splitlines():
        expr = line.removeprefix("acc = ")
        if "if" in line:
            expr, cond = expr.split(" if acc ")
            comp, num = cond[0], int(cond[2:])
            if comp == "<":
                if not acc < num:
                    continue
            else:
                assert comp == ">"
                if not acc > num:
                    continue
        acc = eval(expr, {"acc": acc})
    return acc

def reapply(line, acc_past: set[int], acc_future: set[int]):
    actual_future = set()
    for acc in acc_past:
        expr = line.removeprefix("acc = ")
        if "if" in line:
            expr, cond = expr.split(" if acc ")
            comp, num = cond[0], int(cond[2:])
            if comp == "<":
                if not acc < num:
                    actual_future.add(acc)
                    continue
            else:
                assert comp == ">"
                if not acc > num:
                    actual_future.add(acc)
                    continue
        actual_future.add(eval(expr, {"acc": acc}))
    # there are targets we could not reach
    # e.g. acc = acc + 2 if ac > 0 can never make 1
    assert actual_future.issubset(acc_future)


def uneval_factory(assignment: str) -> Callable[[int], int]:
    _, _, oper0, symb, oper1 = assignment.split()
    match (oper0, symb, oper1):
        case "acc", "+", strop: # y = x + c => x = y - c
            c = int(strop)
            return lambda acc: acc - c
        case strop, "+", "acc": # y = c + x => x = y - c
            c = int(strop)
            return lambda acc: acc - c
        case "acc", "-", strop: # y = x - c => x = y + c
            c = int(strop)
            return lambda acc: acc + c
        case strop, "-", "acc": # y = c - x => x = c - y
            c = int(strop)
            return lambda acc: c - acc
        case ohno:
            raise Exception(f"Unexpected uneval input: {ohno}")

def part2(raw: str):
    acc = {2026}
    for line in otqdm(list(reversed(raw.splitlines()))):
        next_acc = set()
        uneval = uneval_factory(line.split(" if acc ")[0])
        if "if" in line:
            assignment, condition = line.split(" if acc ")
            comp_op, comp_target = condition[0], int(condition[2:])

            if comp_op == "<":
                for future in acc:
                    unevaled = uneval(future)
                    if unevaled < comp_target:
                        next_acc.add(unevaled)
                    if future >= comp_target:
                        next_acc.add(future)
            else:
                for future in acc:
                    unevaled = uneval(future)
                    if unevaled > comp_target:
                        next_acc.add(unevaled)
                    if future <= comp_target:
                        next_acc.add(future)
        else:
            next_acc = {uneval(x) for x in acc}
        if DEBUG:
            reapply(line, next_acc, acc)
        acc = next_acc
        debug_print(len(acc))

    return len(acc)



test1 = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

expected1 = 3545

test2 = test1
expected2 = 40


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
