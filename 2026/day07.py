from collections import defaultdict, namedtuple
from functools import cache
import z3
from z3 import Solver, Real
from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate
from utils.parsing import extract_ints
from utils.printing import debug_print


@degenerate
def parse(raw: str):
    return raw

Pair = namedtuple("Pair", "x y")

def part1(raw: str, shovel_id="SHOVEL"):
    s = Solver()

    @cache
    def Local(_var_id: str):
        return Pair(Real(_var_id + "_x"), Real(_var_id + "_y"))

    shovel = Local(shovel_id)

    for line in raw.splitlines():
        var_id, rest = line.split(" is ")
        var = Local(var_id)
        if rest.startswith("at"):
            x,y = extract_ints(rest)
            s.add(var.x == x)
            s.add(var.y == y)
        elif rest.startswith("between"):
            _, left_id, _, right_id = rest.split()
            left, right = Local(left_id), Local(right_id)
            s.add(left.x + right.x == 2 * var.x)
            s.add(left.y + right.y == 2 * var.y)
        elif "from" in rest:
            _,_,other_id = rest.split()
            x,y = extract_ints(rest)
            other = Local(other_id)
            s.add(other.x + x == var.x)
            s.add(other.y + y == var.y)
        else:
            assert False

    if s.check() == z3.sat:
        # debug_print(s.model())
        return s.model()[shovel.x], s.model()[shovel.y]
    raise Exception("unsat")




def part2(raw: str):
    return part1(raw, "X")


test1 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

expected1 = 10185,13797

test2 = test1
expected2 = None


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    # test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
