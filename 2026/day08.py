from collections import namedtuple
from functools import cache
from itertools import count
from math import ceil, sqrt

from utils import benchmark, test
from utils.advent import get_input
from utils.parsing import extract_ints
from utils.printing import debug_print


def parse(raw: str) -> tuple[str, int, int]:
    seed = raw.split()[1]
    start, length = extract_ints(raw)
    return seed, start, length


def part1(raw: str):
    # generation k added k letters
    seed, start, length = parse(raw)
    start -= 1
    base_gen = int(ceil(sqrt(2*(start + length))))

    pass_list = []
    for i in range(start, start + length):
        idx = get_idx(len(seed), i, base_gen)
        pass_list += seed[idx]
    return "".join(pass_list)

"""
12 1 21 121 2112 21211

123 1 32 313 2313

1234
1234 1
1234 1 32
1234 1 32 143
1234 1 32 143 2314
1234 1 32 143 2314 41231

zzzz a bb ccc dddd eeeee
"""

# how to get the char at index s


"""
find bounds for n give s
assume n >= 0
n is number of generations
s is length after n generations

s = n(n+1)/2

   s        = n(n+1)/2
=> s        > n**2/2
=> 2*s      > n**2
=> sqrt(2s) > n

   s            = n(n+1)/2
=> s            < (n+1)**2/2
=> 2s           < (n+1)**2
=> sqrt(2s)     < n+1
=> sqrt(2s) - 1 < n

=> sqrt(2s) - 1 < n < sqrt(2s)
needed = start + length
have = len(seed)
s = needed - have
  = start + length - len(seed)
"""
@cache
def get_idx(seed_len: int, idx: int, gen: int):
    if idx < seed_len:
        debug_print(f"{idx=} < {seed_len=}, so return idx\n")
        return idx
    prev_gen_len = seed_len + ((gen - 1) * gen)//2
    if idx < prev_gen_len:
        debug_print(f"{idx=} < {prev_gen_len=}, so recurse with get_idx(seed_len, idx, gen-1)\n")
        return get_idx(seed_len, idx, gen-1)
    cur_gen_len = seed_len + (gen * (gen+1))//2
    from_end = cur_gen_len - idx - 1
    next_idx = from_end + gen - 1
    debug_print(f"{gen=}, {cur_gen_len=}, and {idx=} which is at index {from_end} from the end")
    debug_print(f"those chars at the end of {gen=} were pulled from {gen-1} to {gen - 1 + gen}")
    debug_print(f"therefore {next_idx=}\n")
    assert next_idx < prev_gen_len
    return get_idx(seed_len, next_idx, gen)


def part2(raw: str):
    seed, start, length = parse(raw)
    start -= 1
    start += 100_000_000_000_000
    base_gen = int(ceil(sqrt(2*(start + length))))

    pass_list = []
    for i in range(start, start + length):
        idx = get_idx(len(seed), i, base_gen)
        pass_list += seed[idx]
    return "".join(pass_list)


# "0123": 3->0, 0->3, len=4, reverse(start) = len - start - 1

test1 = """Seed: abcde
Password start: 60
Password length: 8"""

expected1 = "dceacbed"

test2 = test1
expected2 = "edebcaac"


def main():
    raw = get_input(__file__)

    test(part1, test1, expected1)
    benchmark(part1, raw)

    # test(part2, test2, expected2)
    # benchmark(part2, raw)


if __name__ == "__main__":
    main()
