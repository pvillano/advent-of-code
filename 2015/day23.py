from utils import benchmark, get_day

test = """inc a
jio a, +2
tpl a
inc a"""


def part1(raw: str, a0=0):
    lines = raw.splitlines()
    i_ptr = 0
    registers = {"a": a0, "b": 0}
    while i_ptr in range(len(lines)):
        line = lines[i_ptr]
        instr, _, rest = line.partition(" ")
        match instr:
            case "hlf":
                registers[rest] //= 2
                i_ptr += 1
            case "tpl":
                registers[rest] *= 3
                i_ptr += 1
            case "inc":
                registers[rest] += 1
                i_ptr += 1
            case "jmp":
                i_ptr += int(rest)
            case "jie":
                register, offset = rest.split(", ")
                if registers[register] % 2 == 0:
                    i_ptr += int(offset)
                else:
                    i_ptr += 1
            case "jio":
                register, offset = rest.split(", ")
                if registers[register] == 1:
                    i_ptr += int(offset)
                else:
                    i_ptr += 1
        a, b = registers['a'], registers['b']
        # print(f"{a=} {b=}")
    return registers["b"]


def part2(raw: str):
    return part1(raw, 1)


def main():
    raw = get_day(23, test, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
