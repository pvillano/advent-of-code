from collections import defaultdict

from utils import benchmark, get_day, extract_ints
from utils.graphs import topological_sort

test1 = """value 5 goes to bot 2
bot 2 gives low to bot 1 and high to bot 0
value 3 goes to bot 1
bot 1 gives low to output 1 and high to bot 0
bot 0 gives low to output 2 and high to output 0
value 2 goes to bot 2"""

expected1 = None

test2 = test1
expected2 = None


def parse(raw: str):
    graph = dict()
    for line in raw.splitlines():
        if line.startswith("value"):
            value, bot = extract_ints(line)
            graph[("value", value)] = (("bot", bot),)
            continue
        start, rest = line.split(" gives low to ")
        out1, out2 = rest.split(" and high to ")
        start_type, start_value = start.split(" ")
        start_value = int(start_value)
        low_type, low_value = out1.split(" ")
        low_value = int(low_value)
        high_type, high_value = out2.split(" ")
        high_value = int(high_value)
        assert (start_type, start_value) not in graph
        graph[(start_type, start_value)] = ((low_type, low_value), (high_type, high_value))
    return graph


def part1(raw: str):
    states = defaultdict(list)
    graph = parse(raw)
    for in_type, in_value in topological_sort(graph):
        if in_type == "value":
            out_type, out_value = graph[(in_type, in_value)][0]
            assert out_type == "bot"
            states[(out_type, out_value)].append(in_value)
            continue
        if in_type == "output":
            continue
        assert in_type == "bot"
        low_high = states[(in_type, in_value)]
        assert len(low_high) == 2
        low_key, high_key = graph[(in_type, in_value)]
        states[low_key].append(min(low_high))
        states[high_key].append(max(low_high))
    for key, values in states.items():
        if key[0] == "bot" and sorted(values) == [17, 61]:
            return key[1]


def part2(raw: str):
    states = defaultdict(list)
    graph = parse(raw)
    for in_type, in_value in topological_sort(graph):
        if in_type == "value":
            out_type, out_value = graph[(in_type, in_value)][0]
            assert out_type == "bot"
            states[(out_type, out_value)].append(in_value)
            continue
        if in_type == "output":
            continue
        assert in_type == "bot"
        low_high = states[(in_type, in_value)]
        assert len(low_high) == 2
        low_key, high_key = graph[(in_type, in_value)]
        states[low_key].append(min(low_high))
        states[high_key].append(max(low_high))
    s = 1
    for key, values in states.items():
        if key[0] == "output" and key[1] in (0, 1, 2):
            s *= values[0]
    return s


def main():
    raw = get_day(10, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
