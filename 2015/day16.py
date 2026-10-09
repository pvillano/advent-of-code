from utils import benchmark, get_day

test = """"""

sue_str = """children: 3
cats: 7
samoyeds: 2
pomeranians: 3
akitas: 0
vizslas: 0
goldfish: 5
trees: 3
cars: 2
perfumes: 1"""
my_sue_dict = {line.split(": ")[0]: int(line.split(": ")[1]) for line in sue_str.split("\n")}


def parse(raw: str):
    sues = dict()
    for line in raw.split("\n"):
        sue_number, rest = line.split(": ", 1)
        sue_number = int(sue_number[4:])
        sue_dict = dict()
        for entry_str in rest.split(", "):
            key, value = entry_str.split(": ")
            sue_dict[key] = int(value)
        sues[sue_number] = sue_dict
    return sues


def part1(raw: str):
    sues = parse(raw)
    ret = []
    for sue_number, sue in sues.items():
        agrees = True
        for entry, count in sue.items():
            if my_sue_dict[entry] != count:
                agrees = False
                break
        if agrees:
            ret.append(sue_number)
    assert len(ret) == 1
    return ret[0]


def part2(raw: str):
    sues = parse(raw)
    ret = []
    for sue_number, sue in sues.items():
        agrees = True
        for entry, count in sue.items():
            if entry in ["cats", "trees"]:
                if my_sue_dict[entry] >= count:
                    agrees = False
            elif entry in ["pomeranians", "goldfish"]:
                if my_sue_dict[entry] <= count:
                    agrees = False
            elif my_sue_dict[entry] != count:
                agrees = False
        if agrees:
            ret.append(sue_number)
    assert len(ret) == 1
    return ret[0]


def main():
    raw = get_day(16, test, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
