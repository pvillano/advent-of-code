from collections import defaultdict
from math import sqrt

from z3 import z3, Real

from utils import benchmark, test
from utils.advent import get_input
from utils.itertools2 import degenerate, flatten


# @degenerate
def parse(raw: str):
    m = defaultdict(set)
    for line in raw.splitlines():
        idee, rest = line.split("-")
        idee = int(idee)
        rest_list = [int(num) for num in rest.split(",")]
        for num in rest_list:
            m[num].add(idee)
            m[idee].add(num)
    return m


def make_atlas(raw: str):
    adj_set = parse(raw)
    adj_list = {k:list(v) for k,v in adj_set.items()}
    corners = [k for k, v in adj_list.items() if len(v) == 2]
    assert len(corners) == 4

    count = sqrt(len(adj_list))
    assert int(count) == count
    count = int(count)

    atlas = [[None] * count for _ in range(count)]

    # the first corner chosen wlog
    atlas[0][0] = corners[0]
    # the second node chosen wlog
    atlas[0][1] = adj_list[corners[0]][0]
    for col in range(2, count):
        for candidate in adj_list[atlas[0][col-1]]:
            if candidate == atlas[0][col-2]:
                continue
            if len(adj_list[candidate]) > 3:
                continue
            atlas[0][col] = candidate
            break

    # for each following row
    for row in range(1, count):
        # the first node is chosen as adjacent to above
        # but not already used
        for candidate in adj_list[atlas[row-1][0]]:
            if candidate == atlas[row-1][1]:
                continue
            if row - 2 >= 0 and candidate == atlas[row-2][0]:
                continue
            atlas[row][0] = candidate
        # remaining nodes are tangent to above and left,
        # but not already used
        for col in range(1, count):
            candidate_set = adj_set[atlas[row][col-1]].intersection(adj_set[atlas[row-1][col]])
            assert len(candidate_set) == 2
            a, b = candidate_set
            if atlas[row - 1][col-1] == a:
                atlas[row][col] = b
            else:
                atlas[row][col] = a

    flatlass = list(flatten(atlas))
    assert len(flatlass) == len(set(flatlass))
    return atlas

def part1(raw: str):
    atlas = make_atlas(raw)
    count = len(atlas)
    ans = atlas[count//2][count//2]
    assert ans != 1549
    return ans





def part2(raw: str):
    # I'm using a solver to find the transform of the coordinates
    # (x*a+x*b+c, x*d+y*e+f) = (?,?)
    atlas = make_atlas(raw)
    a = Real('a')
    b = Real('b')
    c = Real('c')
    d = Real('d')
    e = Real('e')
    f = Real('f')


    def findfind(k):
        for i, l in enumerate(atlas):
            for j, x in enumerate(l):
                if x == k:
                    return i,j
        assert False
    s = z3.Solver()

    coords = [
        [-1,-1],
        [47,30],
        [29,59],
        [56,35],
    ]

    for i in [1,2,3]:
        x, y = findfind(i)
        s.add(a*x + b*y + c == coords[i][0])
        s.add(d*x + e*y + f == coords[i][1])


    x,y = findfind(2026)
    ansx = Real('ansx')
    ansy = Real('ansy')
    s.add(a * x + b * y + c == ansx)
    s.add(d * x + e * y + f == ansy)
    # check satisfiability and print model
    if s.check() == z3.sat:
        print(s.model()[ansx],s.model()[ansy])
    else:
        print("unsat")

test1 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

expected1 = 6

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
