from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

from utils import get_input, test, benchmark
from utils.itertools2 import degenerate

ApplyLambda = Callable[[int|None], int|None]
ApplyPairLambda = Callable[[int|None,int|None], tuple[int|None,int|None]]

def apply_factory(var_op_var: str) -> ApplyLambda:
    oper0, symb, oper1 = var_op_var.split()
    match (oper0, symb, oper1):
        case "acc", "+", strop:
            c = int(strop)
            return lambda acc: acc + c if acc is not None else None
        case strop, "+", "acc":
            c = int(strop)
            return lambda acc: c + acc if acc is not None else None
        case "acc", "-", strop:
            c = int(strop)
            return lambda acc: acc - c if acc is not None else None
        case strop, "-", "acc":
            c = int(strop)
            return lambda acc: c - acc if acc is not None else None
        case ohno:
            raise Exception(f"Unexpected unapply input: {ohno}")


def apply_pair_factory(var_op_var: str) -> ApplyPairLambda:
    apply = apply_factory(var_op_var)
    flips = " - acc" in var_op_var
    if flips:
        return lambda a, b: (apply(b), apply(a))
    else:
        return lambda a, b: (apply(a), apply(b))

@dataclass
class Condition:
    op: Literal['<', '>'] | None
    val: int

@dataclass
class ParsedLine:
    apply: ApplyLambda
    apply_pair: ApplyPairLambda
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
    def recurse(instr: int, in_start: int | None, in_stop_incl: int | None) -> int:
        if instr == len(parsed):
            gt_left = in_start is None or 2026 >= in_start
            lt_right = in_stop_incl is None or 2026 <= in_stop_incl
            if gt_left and lt_right:
                return 1
            return 0
        line = parsed[instr]
        params = (instr, in_start, in_stop_incl)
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
            cache_val = recurse(instr + 1, out_start, out_stop_incl)
            manual_cache[params] = cache_val
            return cache_val
        if params in manual_cache:
            return manual_cache[params]

        assert ((in_start is None or in_start <= line.cond.val)
                and (in_stop_incl is None or line.cond.val <= in_stop_incl))


        if line.cond.op == "<":
            pairs = line.apply_pair(in_start, line.cond.val - 1), (line.cond.val, in_stop_incl)
        else:
            pairs = (in_start, line.cond.val), line.apply_pair(line.cond.val + 1, in_stop_incl)

        match pairs[0][0], pairs[1][0]:
            case None, None: pass
            case None, _: pass
            case _, None:
                pairs = (pairs[1], pairs[0])
            case a, b:
                if b < a:
                    pairs = (pairs[1], pairs[0])


        cache_val = recurse(instr + 1, *pairs[0]) + recurse(instr + 1, *pairs[1])
        manual_cache[params] = cache_val
        return cache_val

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

    # test(part1, test1, expected1)
    # benchmark(part1, raw)

    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
