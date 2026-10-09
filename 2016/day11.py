from utils import benchmark, get_day, test

test1 = """The first floor contains a hydrogen-compatible microchip and a lithium-compatible microchip.
The second floor contains a hydrogen generator.
The third floor contains a lithium generator.
The fourth floor contains nothing relevant."""

expected1 = 11

test2 = test1
expected2 = None


def parse(raw: str):
    lines = raw.splitlines()
    floors = []
    elements = []
    for line in lines[:-1]:
        tokens = (line.removesuffix(".").split(" contains ")[1].replace(" and ", ", ").split(", "))
        chips = []
        generators = []
        for token in tokens:
            a, element, machine_type = token.split(" ")
            element = element.split("-")[0]
            elements.append(element)
            if machine_type == "microchip":
                chips.append(element)
            elif machine_type == "generator":
                generators.append(element)
            else:
                assert False
        floors.append((chips, generators))
    floors.append(([], []))
    itoa = sorted(set(elements))
    atoi = {s: i for i, s in enumerate(itoa)}
    intfloors = []
    for floor in floors:
        new_floor = []
        for machine_list in floor:
            new_floor.append([atoi[s] for s in machine_list])
        intfloors.append(tuple(new_floor))
    return intfloors


def is_safe(floors):
    for chips, generators in floors:
        if bool(set(generators) - set(chips)) and bool(set(chips) - set(generators)):
            return False
    return True


def part1(raw: str):
    floors = parse(raw)
    # elevator contains one or two chips
    elevator = 0



def part2(raw: str):
    lines = parse(raw)


def main():
    test(part1, test1, expected1)
    raw = get_day(11, override=True)
    benchmark(part1, raw)
    test(part2, test2, expected2)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
