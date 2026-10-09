from itertools import product, combinations, chain
from math import ceil

from utils import benchmark, get_day, extract_ints

test = """Hit Points: 12
Damage: 7
Armor: 2"""

shop = """Weapons:    Cost  Damage  Armor
Dagger        8     4       0
Shortsword   10     5       0
Warhammer    25     6       0
Longsword    40     7       0
Greataxe     74     8       0

Armor:      Cost  Damage  Armor
Leather      13     0       1
Chainmail    31     0       2
Splintmail   53     0       3
Bandedmail   75     0       4
Platemail   102     0       5

Rings:      Cost  Damage  Armor
Damage +1    25     1       0
Damage +2    50     2       0
Damage +3   100     3       0
Defense +1   20     0       1
Defense +2   40     0       2
Defense +3   80     0       3"""


def parse(raw: str):
    return extract_ints(raw)


def parse_shop():
    weapons, armor, rings = shop.split("\n\n")
    weapons = [extract_ints(line) for line in weapons.splitlines()[1:]]
    armor = [(0, 0, 0)] + [extract_ints(line) for line in armor.splitlines()[1:]]
    rings = [(0, 0, 0), (0, 0, 0), ] + [extract_ints(line)[1:] for line in rings.splitlines()[1:]]
    return weapons, armor, rings


def part1(raw: str):
    boss_hp, boss_dmg, boss_armor = parse(raw)
    p1_hp = 100
    weapons, armors, rings = parse_shop()
    builds = []
    for weapon, armor, (ring1, ring2) in product(weapons, armors, combinations(rings, 2)):
        build = list(map(sum, zip(weapon, armor, ring1, ring2)))
        builds.append(tuple(build))
    builds = sorted(set(builds))
    for cost, p1_damage, p1_armor in builds:
        p1_net = max(p1_damage - boss_armor, 1)
        boss_net = max(boss_dmg - p1_armor, 1)
        ttk_boss = int(ceil(boss_hp/p1_net))
        ttk_p1 = int(ceil(p1_hp/boss_net))
        if ttk_boss <= ttk_p1:
            return cost


def part2(raw: str):
    boss_hp, boss_dmg, boss_armor = parse(raw)
    p1_hp = 100
    weapons, armors, rings = parse_shop()
    builds = []
    for weapon, armor, (ring1, ring2) in product(weapons, armors, combinations(rings, 2)):
        build = list(map(sum, zip(weapon, armor, ring1, ring2)))
        builds.append(tuple(build))
    builds = sorted(set(builds))
    for cost, p1_damage, p1_armor in reversed(builds):
        p1_net = max(p1_damage - boss_armor, 1)
        boss_net = max(boss_dmg - p1_armor, 1)
        ttk_boss = int(ceil(boss_hp/p1_net))
        ttk_p1 = int(ceil(p1_hp/boss_net))
        if ttk_boss > ttk_p1:
            return cost


def main():
    raw = get_day(21, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
