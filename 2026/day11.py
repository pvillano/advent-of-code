from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

from utils import get_input, test, benchmark
from utils.itertools2 import degenerate
from utils.math2 import IntNegativeInfinity, IntPosInfinity
from utils.printing import debug_print

type ApplyLambda[T: (IntNegativeInfinity, int, IntPosInfinity)] = Callable[[T], T]
type ApplyPairLambda = Callable[[int | IntNegativeInfinity, int | IntPosInfinity], tuple[int | IntNegativeInfinity, int | IntPosInfinity]]

def apply_factory(var_op_var: str) -> ApplyLambda:
    oper0, symb, oper1 = var_op_var.split()
    match (oper0, symb, oper1):
        case "acc", "+", strop:
            c = int(strop)
            return lambda acc: acc + c
        case strop, "+", "acc":
            c = int(strop)
            return lambda acc: acc + c
        case "acc", "-", strop:
            c = int(strop)
            return lambda acc: acc - c
        case strop, "-", "acc":
            c = int(strop)
            return lambda acc: -acc + c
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

def part2(raw: str):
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
    manual_cache: dict[tuple[int,int | IntNegativeInfinity, int | IntPosInfinity], int] = dict()
    calls = [0]
    hits = [0]
    def recurse(instruction_ptr: int, in_start: int | IntNegativeInfinity, in_stop_incl: int | IntPosInfinity) -> int:
        calls[0] += 1
        assert in_start <= in_stop_incl

        # perform outside of cache since recomputing is faster(?)
        if instruction_ptr == len(parsed):
            gt_left = in_start <= 2026
            lt_right = in_stop_incl >= 2026
            if gt_left and lt_right:
                return 1
            return 0

        line = parsed[instruction_ptr]
        params = (instruction_ptr, in_start, in_stop_incl)

        if params in manual_cache:
            hits[0] += 1
            return manual_cache[params]

        # always apply
        if (line.cond is None
                or (line.cond.op == '<' and (in_stop_incl < line.cond.val))
                or (line.cond.op == '>' and (in_start > line.cond.val))):
            # the number of valid starting numbers for line k in the range (in_start, in_stop)
            # is equal to the number of valid starting numbers for line k+1
            #                                          in the range (out_start, out_stop_incl)
            out_start, out_stop_incl = line.apply_pair(in_start, in_stop_incl)
            cache_val = recurse(instruction_ptr + 1, out_start, out_stop_incl)
            manual_cache[params] = cache_val
            return cache_val


        # never apply
        if ((line.cond.op == '<' and (in_start >= line.cond.val) or
            (line.cond.op == '>' and (in_stop_incl <= line.cond.val)))):
            cache_val = recurse(instruction_ptr + 1, in_start, in_stop_incl)
            manual_cache[params] = cache_val
            return cache_val

        assert in_start <= line.cond.val <= in_stop_incl

        if line.cond.op == "<":
            interval_a, interval_b = line.apply_pair(in_start, line.cond.val - 1), (line.cond.val, in_stop_incl)
        else:
            interval_a, interval_b = (in_start, line.cond.val), line.apply_pair(line.cond.val + 1, in_stop_incl)

        if interval_a[0] > interval_b[0] :
            interval_a, interval_b = interval_b, interval_a


        cache_val = 0
        if interval_a[0] <= interval_a[1]:
            cache_val += recurse(instruction_ptr + 1, *interval_a)
        if interval_b[0] <= interval_b[1]:
            cache_val += recurse(instruction_ptr + 1, *interval_b)
        manual_cache[params] = cache_val
        return cache_val

    answer = recurse(0,IntNegativeInfinity(),IntPosInfinity())
    print(f"{len(manual_cache)=} calls={calls[0]} cache_hits={hits[0]}")
    return answer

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
