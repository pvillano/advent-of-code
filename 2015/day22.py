from math import inf

from utils import benchmark, get_day, extract_ints

test = """Hit Points: 14
Damage: 8"""


def parse(raw: str):
    return extract_ints(raw)


def options(p_hp, mana, b_hp, shield, poison, recharge):
    if not poison and mana >= 173:
        yield "p"
    if not recharge and mana >= 229:
        yield "r"
    if mana >= 53:
        yield "m"
    if mana >= 73:
        yield "d"
    if not shield and mana >= 113:
        yield "s"


def take_turn(p_hp, mana, b_hp, shield, poison, recharge):
    """returns total mana spent"""
    # player turn
    p_hp -= 1
    if shield:
        shield -= 1
    if poison:
        b_hp -= 3
        poison -= 1
    if recharge:
        mana += 101
        recharge -= 1

    if p_hp <= 0:
        return

    if b_hp <= 0:
        yield [0, ""]
        return

    old_stats = p_hp, mana, b_hp, shield, poison, recharge
    for option in options(p_hp, mana, b_hp, shield, poison, recharge):
        p_hp, mana, b_hp, shield, poison, recharge = old_stats
        total_mana_spent = 0
        match option:
            case "m":
                total_mana_spent = 53
                b_hp -= 4
            case "d":
                total_mana_spent = 73
                p_hp += 2
                b_hp -= 2
            case "s":
                total_mana_spent = 113
                shield = 6
            case "p":
                total_mana_spent = 173
                poison = 6
            case "r":
                total_mana_spent = 229
                recharge = 5
        mana -= total_mana_spent
        if b_hp <= 0:
            yield [total_mana_spent, option]
            continue
        # boss turn
        if shield:
            p_arm = 7
            shield -= 1
        else:
            p_arm = 0
        if poison:
            b_hp -= 3
            poison -= 1
        if recharge:
            mana += 101
            recharge -= 1

        p_hp -= max(1, b_damage - p_arm)


        if b_hp <= 0:
            yield [total_mana_spent, option]
            continue

        if p_hp <= 0:
            continue

        if mana > 0:
            for tms2 in take_turn(p_hp, mana, b_hp, shield, poison, recharge):
                yield [total_mana_spent, option] + tms2


b_damage = 0


def part1(raw: str):
    print(raw)
    global b_damage
    b_hp_start, b_damage = parse(raw)
    best = inf
    for total_mana_used in take_turn(50, 500, b_hp_start, 0, 0, 0):
        if sum(total_mana_used[::2]) < best:
            best = sum(total_mana_used[::2])
            print(best, total_mana_used)


def part2(raw: str):
    global b_damage
    b_hp_start, b_damage = parse(raw)
    #1242 too high


def main():
    raw = get_day(22, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
