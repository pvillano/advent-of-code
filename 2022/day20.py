import operator
from collections import defaultdict, deque, Counter
from copy import copy, deepcopy
from functools import cache, lru_cache, partial, reduce
from itertools import (
    accumulate,
    count,
    cycle,
    product,
    permutations,
    combinations,
    pairwise,
)
from math import sqrt, floor, ceil, gcd, sin, cos, atan2

from otqdm import otqdm

from utils import benchmark, debug_print, debug_print_grid, debug_print_sparse_grid, get_day, pipe

test = """1
2
-3
3
-2
0
4"""

raw = get_day(20, test)
lines = raw.split("\n")
nums = tuple(map(int, lines))


def part1():
    working_list = list(range(len(nums)))
    debug_print(*[str(nums[idx]).rjust(2) for idx in working_list], sep=", ")
    for i in range(len(nums)):
        from_idx = working_list.index(i)
        working_list.pop(from_idx)
        new_idx = (nums[i] + from_idx) % len(working_list)
        working_list.insert(new_idx, i)
        debug_print(*[str(nums[idx]).rjust(2) for idx in working_list], sep=", ")

    idx0 = working_list.index(nums.index(0))

    def it():
        for x in (1000, 2000, 3000):
            idx = (x + idx0) % len(working_list)
            num_id = working_list[idx]
            num = nums[num_id]
            debug_print(":", num)
            yield num

    return sum(it())


def part2():
    my_nums = [num*811589153 for num in nums]
    working_list = list(range(len(my_nums)))
    debug_print(*[str(my_nums[idx]).rjust(2) for idx in working_list], sep=", ")
    for _ in range(10):
        for i in range(len(my_nums)):
            from_idx = working_list.index(i)
            working_list.pop(from_idx)
            new_idx = (my_nums[i] + from_idx) % len(working_list)
            working_list.insert(new_idx, i)
        debug_print(*[str(my_nums[idx]).rjust(2) for idx in working_list], sep=", ")

    idx0 = working_list.index(my_nums.index(0))

    def it():
        for x in (1000, 2000, 3000):
            idx = (x + idx0) % len(working_list)
            num_id = working_list[idx]
            num = my_nums[num_id]
            debug_print(":", num)
            yield num

    return sum(it())


if __name__ == "__main__":
    benchmark(part1)
    benchmark(part2)
