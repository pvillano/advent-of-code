from collections import deque, defaultdict
from itertools import chain
from random import Random

from utils import benchmark, get_day, debug_print
from utils.graphs import topological_sort

test = """123 -> x
456 -> y
x AND y -> d
x OR y -> e
x LSHIFT 2 -> f
y RSHIFT 2 -> g
NOT x -> h
NOT y -> i"""


def preparse(raw: str):
    for line in raw.split("\n"):
        action, result = line.split(" -> ")
        if action.isalpha():
            yield "COPY", result, action, None
        elif action.isnumeric():
            yield "ASS", result, int(action), None
        elif action.startswith("NOT"):
            yield "NOT", result, action.split(' ')[-1], None
        else:
            r1, verb, r2 = action.split(' ')

            try:
                r1 = int(r1)
            except ValueError:
                pass
            try:
                r2 = int(r2)
            except ValueError:
                pass

            yield verb, result, r1, r2


def parse(raw):
    lines = list(preparse(raw))
    first_part = [line for line in lines if line[0] == "ASS"]
    other_parts = {line[1]: line for line in lines if line[0] != "ASS"}
    assert len(first_part) + len(other_parts) == len(lines)
    feeds_into = defaultdict(set)
    # TODO: fix ints getting into feeds_into
    for action, out, in1, in2 in other_parts.values():
        # noinspection PyStatementEffect
        feeds_into[out]  # this has an effect lol
        match action:
            case "ASS":
                assert False
            case "COPY":
                feeds_into[in1].add(out)
            case "AND":
                feeds_into[in1].add(out)
                feeds_into[in2].add(out)
            case "OR":
                feeds_into[in1].add(out)
                feeds_into[in2].add(out)
            case "RSHIFT":
                feeds_into[in1].add(out)
            case "LSHIFT":
                feeds_into[in1].add(out)
            case "NOT":
                feeds_into[in1].add(out)
            case _:
                assert False
    assignment_order = topological_sort(feeds_into)
    yield from first_part
    for out_register in assignment_order:
        if out_register in other_parts:
            yield other_parts[out_register]


def part1(raw: str):
    lines = list(parse(raw))
    assert len(lines) == len(list(preparse(raw)))
    registers = {'a': 0}
    for action, out, in1, in2 in lines:
        if isinstance(in1, str):
            in1 = registers[in1]
        if isinstance(in2, str):
            in2 = registers[in2]
        match action:
            case "ASS":
                registers[out] = in1
            case "COPY":
                registers[out] = in1
            case "AND":
                registers[out] = in1 & in2
            case "OR":
                registers[out] = in1 | in2
            case "RSHIFT":
                registers[out] = in1 >> in2
            case "LSHIFT":
                registers[out] = (in1 << in2) & 65535
            case "NOT":
                registers[out] = 65535 - in1
    debug_print(registers)
    return registers['a']


def part2(raw: str):
    lines = list(parse(raw))
    assert len(lines) == len(list(preparse(raw)))

    def process_lines(l):
        registers = {'a': 0}
        for action, out, in1, in2 in l:
            if isinstance(in1, str):
                in1 = registers[in1]
            if isinstance(in2, str):
                in2 = registers[in2]
            match action:
                case "ASS":
                    registers[out] = in1
                case "COPY":
                    registers[out] = in1
                case "AND":
                    registers[out] = in1 & in2
                case "OR":
                    registers[out] = in1 | in2
                case "RSHIFT":
                    registers[out] = in1 >> in2
                case "LSHIFT":
                    registers[out] = (in1 << in2) & 65535
                case "NOT":
                    registers[out] = 65535 - in1
        return registers['a']

    a = process_lines(lines)
    new_lines = chain([("ASS", "b", a, None)], filter(lambda x: x[1] != 'b', lines))
    return process_lines(new_lines)


def main():
    raw = get_day(7, test, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
