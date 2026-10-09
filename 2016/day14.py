from functools import cache
from hashlib import md5
from itertools import count

from utils import benchmark, get_day, test
from utils.otqdm import otqdm

test1 = """abc"""

expected1 = 22728

test2 = test1
expected2 = 22551


def runs(s: str, c: int) -> str:
    zoop = zip(*[s[i:] for i in range(c)])
    for window in zoop:
        if len(set(window)) == 1:
            return window[0]
    return ""


def part1(raw: str):
    keycount = 0
    base = md5(raw.encode('ascii'), usedforsecurity=False)
    for i in count():
        bb = base.copy()
        bb.update(str(i).encode('ascii'))
        if ch := runs(bb.hexdigest(), 3):
            want = ch * 5
            for j in range(i + 1, i + 1001):
                bbb = base.copy()
                bbb.update(str(j).encode('ascii'))
                if want in bbb.hexdigest():
                    keycount += 1
                    if keycount == 64:
                        return i

@cache
def md64(s, n=2017):
    for _ in range(n):
        s = md5(s.encode('ascii'), usedforsecurity=False).hexdigest()
    return s


assert md64("abc0") == "a107ff634856bb300138cac6568c0f24"


def part2(raw: str):
    def it():
        keycount = 0
        for i in count():
            bb = md64(raw + str(i))
            if ch := runs(bb, 3):
                want = ch * 5
                for j in range(i + 1, i + 1001):
                    bbb = md64(raw + str(j))
                    if want in bbb:
                        keycount += 1
                        yield i
                        if keycount == 64:
                            return
    last = 0
    for i in otqdm(it(), len_iterator=64):
        last = i
    return last


def main():
    # test(part1, test1, expected1)
    raw = get_day(14, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
