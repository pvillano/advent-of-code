from dataclasses import dataclass
from functools import cache
from math import inf
from typing import Callable, Literal

from utils import benchmark, test
from utils.advent import get_input, DEBUG
from utils.itertools2 import degenerate
from utils.otqdm import otqdm
from utils.printing import debug_print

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

def reapply(line, acc_past: list[int], acc_future: list[int]):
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

@cache
def unapply_factory(assignment: str) -> Callable[[int], int]:
    oper0, symb, oper1 = assignment.split()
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
            raise Exception(f"Unexpected unapply input: {ohno}")

def part2allocy(raw: str, max_lines=None):
    # 92 in 20s
    # 93 in 25s
    acc = [2026]
    for line in (list(reversed(raw.splitlines()))[:max_lines]):
    # for line in otqdm(list(reversed(raw.splitlines()))[:max_lines]):
        next_acc: list[int] = list()
        unapply = unapply_factory(line.split(" if acc ")[0])
        if "if" in line:
            assignment, condition = line.split(" if acc ")
            comp_op, comp_target = condition[0], int(condition[2:])

            if comp_op == "<":
                for future in acc:
                    unapplyed = unapply(future)
                    if unapplyed < comp_target:
                        next_acc.append(unapplyed)
                    if future >= comp_target:
                        next_acc.append(future)
            else:
                for future in acc:
                    unapplyed = unapply(future)
                    if unapplyed > comp_target:
                        next_acc.append(unapplyed)
                    if future <= comp_target:
                        next_acc.append(future)
        else:
            next_acc = [unapply(x) for x in acc]
        if DEBUG:
            reapply(line, next_acc, acc)
            assert len(next_acc) == len(set(next_acc))
        acc = next_acc
        debug_print(len(acc))

    return len(acc)

def gen(line: str, acc):
    """
    produce the right count or does it?
    if 5 is a target for | acc = acc - 10 if acc > 5
    for any step, futures can be reached in multiple ways
    but each past leads to only one future
    we never count the same past twice because each past has only one future
    """
    unapply = unapply_factory(line.split(" if acc ")[0])
    if "if" in line:
        assignment, condition = line.split(" if acc ")
        comp_op, comp_target = condition[0], int(condition[2:])
        if comp_op == "<":
            for future in acc:
                unapplyed = unapply(future)
                if unapplyed < comp_target:
                    yield unapplyed
                if future >= comp_target:
                    yield future
        else:
            for future in acc:
                unapplyed = unapply(future)
                if unapplyed > comp_target:
                    yield unapplyed
                if future <= comp_target:
                    yield future
    else:
        for x in acc:
            yield unapply(x)

# def part2(raw: str):
#     for n in otqdm(range(len(raw.splitlines()))):
#         part2allocy(raw, n)


def part2generator(raw: str):
    # slower than the list version? no. counted incorrectly
    # list
    # 92 in 1:21
    # 93 in 1:42
    # 92 in 1:42
    # 93 in 2:10
    tot = 0
    for n in otqdm(range(len(raw.splitlines()))):
    # for n in [len(raw.splitlines())]:
        ator = [2026]
        tot = 0
        for line in list(reversed(raw.splitlines()))[:n+1]:
            ator = gen(line, ator)
        for _ in ator:
            tot += 1
    return tot

def apply_factory(var_op_var: str) -> Callable[[int], int]:
    oper0, symb, oper1 = var_op_var.split()
    match (oper0, symb, oper1):
        case "acc", "+", strop:
            c = int(strop)
            return lambda acc: acc + c
        case strop, "+", "acc":
            c = int(strop)
            return lambda acc: c + acc
        case "acc", "-", strop:
            c = int(strop)
            return lambda acc: acc - c
        case strop, "-", "acc":
            c = int(strop)
            return lambda acc: c - acc
        case ohno:
            raise Exception(f"Unexpected unapply input: {ohno}")

def apply_pair_factory(var_op_var: str) -> Callable[[int, int], tuple[int, int]]:
    transform = apply_factory(var_op_var)
    flips = " - acc" in var_op_var
    if flips:
        return lambda a, b: (transform(b), transform(a))
    else:
        return lambda a, b: (transform(a), transform(b))

def part2top_down(raw: str):
    """
    getting way too complicated for something that might be useless

    start with the span list [ <(-inf, inf), 1>]
    propagate the span list through each instruction

    acc = acc + 10 if acc > 3
        [ <(-inf, inf), 1>] => [ <(-inf, 3), 1>, <(14, inf), 1>]
    acc = acc - 2 if acc > 3
        [<(0,6), 1>] => 0,1,2,3,2,3,4 == [<(0, 1), 1>, <(2, 3), 2>, <(4, 4), 1>]

    """
    spans = [(-inf, inf)]
    for line in raw.splitlines():
        line = line.removeprefix("acc = ")
        var_op_var = line.split(" if ")[0]
        transform = apply_factory(var_op_var)
        transform_pair = apply_pair_factory(var_op_var)

        if "if" not in line:
            spans = [transform_pair(start, stop) for start, stop in spans]
            continue
        assert "if" in line

        comp_op_str, comp_var_str = line.split(" if acc ")[1].split()
        comp_var = int(comp_var_str)
        
        left_spans = []
        crossing_span = None
        right_spans = []
        for start, stop in spans:
            if comp_op_str == '>':
                if start > comp_var:
                    left_spans.append(transform_pair(start, stop))
                elif comp_var > stop:
                    right_spans.append((start, stop))
            else:
                assert comp_op_str == '<'
                if stop < comp_var:
                    pass
                elif comp_var < start:
                    pass

@dataclass
class Condition:
    op: Literal['<', '>'] | None
    val: int

@dataclass
class ParsedLine:
    apply: Callable[[int], int]
    apply_pair: Callable[[int, int], tuple[int, int]]
    flips: bool
    cond: Condition | None


@degenerate
def forward_parse(raw: str):
    for line in raw.splitlines():
        line = line.removeprefix("acc = ")
        head_str = line.split(" if acc ")[0]
        cond = None
        if "if" in line:
            *_, cond_op, cond_val_str = line.split()
            assert cond_op == '>' or cond_op == '<'
            cond = Condition(cond_op, int(cond_val_str))
        yield ParsedLine(
            apply=apply_factory(head_str),
            apply_pair=apply_pair_factory(head_str),
            cond=cond,
            flips="- acc" in line
        )

def part2bottom_up_symbolic(raw: str):
    """
    the number of possibilities created by this BACKSTEP:
    if there is no condition then no change
    if the instruction is injective then no change
        where c > 0
        e.g. acc = acc + c if acc > d
        e.g. acc = acc - c if acc < d
    if the instruction is not injective then increases by ???
        where c > 0
        e.g. acc1 = acc0 - c if acc > d
            any acc1 between d and d-c is duplicated
        recurse(step=k, -inf, inf) = recurse(step=k+1, -inf, d-c)
            + 2*recurse(step=k+1, d-c, d)
            + recurse(step=k+1, d, inf)
        recurse(step=k, a, b) = recurse(step=k-1, a, d-c)  # if a < d-c
            + 2*recurse(step=k+1, d-c, d) # for what of (d-c, d) is within a,b
            + recurse(step=k+1, d, b) # if b > d

    """
    parsed = forward_parse(raw)
    manual_cache: dict[tuple[int,int | None,int | None], int] = dict()
    def recurse(instr: int, in_start: int | None, in_stop_incl: int | None):
        if instr == len(parsed):
            gt_left = in_start is None or 2026 >= in_start
            lt_right = in_stop_incl is None or 2026 <= in_stop_incl
            if gt_left and lt_right:
                return 1
            return 0
        line = parsed[instr]
        if (line.cond is None
                or (line.cond.op == '<' and (in_stop_incl is not None and in_stop_incl < line.cond.val))
                or (line.cond.op == '>' and (in_start is not None and in_start > line.cond.val))):
            # the number of valid starting numbers for line k in the range (in_start, in_stop)
            # is equal to the number of valid starting numbers for line k+1
            #                                          in the range (out_start, out_stop_incl)
            out_start = line.apply(in_start) if in_start is not None else None
            out_stop_incl = line.apply(in_stop_incl) if in_stop_incl is not None else None
            if line.flips:
                out_start, out_stop_incl = out_stop_incl, out_start
            return recurse(instr + 1, out_start, out_stop_incl)
        params = (instr, in_start, in_stop_incl)
        if params in manual_cache:
            return manual_cache[params]

        assert ((in_start is None or in_start <= line.cond.val)
                and (in_stop_incl is None or line.cond.val <= in_stop_incl))


        if line.cond.op == "<":
            pairs = line.apply_pair(in_start, line.cond.val - 1)

        raise NotImplementedError

        # the actual hard part lol

    return recurse(0,None,None)

part2 = part2bottom_up_symbolic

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
