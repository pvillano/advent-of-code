from utils import benchmark, get_day, test

test1 = """cpy 41 a
inc a
inc a
dec a
jnz a 2
dec a"""

expected1 = 42

test2 = test1
expected2 = None


def parse(raw: str):
    parsed = []
    for line in raw.splitlines():
        op, *args = line.split()
        args = [int(arg) if not arg.isalpha() else arg for arg in args]
        parsed.append((op, *args))
    return parsed


def part1(raw: str):
    code = parse(raw)
    registers = {k: 0 for k in 'abcd'}
    instr_ptr = 0
    while instr_ptr < len(code):
        op, *args = code[instr_ptr]
        match op:
            case 'inc':
                registers[args[0]] += 1
                instr_ptr += 1
            case 'dec':
                registers[args[0]] -= 1
                instr_ptr += 1
            case "cpy":
                x, y = args
                if isinstance(x, str):
                    x = registers[x]
                registers[y] = x
                instr_ptr += 1
            case "jnz":
                register, offset = args
                if isinstance(register, str):
                    register = registers[register]
                if register != 0:
                    instr_ptr += offset
                else:
                    instr_ptr += 1
    return registers['a']


def part2(raw: str):
    code = parse(raw)
    registers = {k: 0 for k in 'abcd'}
    registers['c'] = 1
    instr_ptr = 0
    while instr_ptr < len(code):
        op, *args = code[instr_ptr]
        match op:
            case 'inc':
                registers[args[0]] += 1
                instr_ptr += 1
            case 'dec':
                registers[args[0]] -= 1
                instr_ptr += 1
            case "cpy":
                x, y = args
                if isinstance(x, str):
                    x = registers[x]
                registers[y] = x
                instr_ptr += 1
            case "jnz":
                register, offset = args
                if isinstance(register, str):
                    register = registers[register]
                if register != 0:
                    instr_ptr += offset
                else:
                    instr_ptr += 1
    return registers['a']


def main():
    test(part1, test1, expected1)
    raw = get_day(12, override=True)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
