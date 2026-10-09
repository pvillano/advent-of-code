import concurrent.futures
import multiprocessing
import operator
from collections import defaultdict, deque, Counter
from copy import copy, deepcopy
from functools import cache, lru_cache, partial, reduce
from itertools import (
    accumulate,
    count,
    cycle,
    product,
    permutations,
    combinations,
    pairwise,
)
from math import sqrt, floor, ceil, gcd, sin, cos, atan2, inf
from multiprocessing import Pool

from tqdm import tqdm

from otqdm import otqdm

from utils import benchmark, debug_print, get_day, pipe, extract_ints, debug_print_recursive

test = """Blueprint 1:
  Each ore robot costs 4 ore.
  Each clay robot costs 2 ore.
  Each obsidian robot costs 3 ore and 14 clay.
  Each geode robot costs 2 ore and 7 obsidian.
Blueprint 2:
  Each ore robot costs 2 ore.
  Each clay robot costs 3 ore.
  Each obsidian robot costs 3 ore and 8 clay.
  Each geode robot costs 3 ore and 12 obsidian.""".replace("\n  ", " ")

raw = get_day(19, test)
lines = raw.split("\n")


def parse(lines=lines):
    blueprints = dict()
    for line in lines:
        int_list = extract_ints(line)
        bp_number, ore_ore, clay_ore, obsidian_ore, obsidian_clay, geode_ore, geode_obsidian = map(int, int_list)
        # ore, clay, obs
        blueprints[bp_number] = [
            [ore_ore, 0, 0, 0],
            [clay_ore, 0, 0, 0],
            [obsidian_ore, obsidian_clay, 0, 0],
            [geode_ore, 0, geode_obsidian, 0]]
    return blueprints


def vadd(a: tuple[int], b: tuple[int]):
    return tuple([aa + bb for aa, bb in zip(a, b)])


def vlte(a, b):
    return all([aa <= bb for aa, bb in zip(a, b)])


def vsub(a, b):
    return tuple([aa - bb for aa, bb in zip(a, b)])


def vmin(a, b):
    return tuple([min(aa, bb) for aa, bb in zip(a, b)])


def benchmark_blueprint(blueprint: list[list[int, ...], ...]):
    max_of_each_robot = list(map(max, zip(*blueprint)))
    max_of_each_robot[-1] = inf
    max_of_each_robot = tuple(max_of_each_robot)

    @cache
    def dfs(robots=(1, 0, 0, 0), resources=(0, 0, 0, 0), time_left=24):
        if time_left == 0:
            return resources[-1]
        best = 0
        options_explored = 0
        for i in range(4):
            # don't build what you can't afford
            if not vlte(blueprint[i], resources):
                continue
            # don't produce more than you can consume
            if robots[i] == max_of_each_robot[i]:
                continue
            next_robots = list(robots)
            next_robots[i] += 1
            next_robots = tuple(next_robots)

            max_useful_resources = tuple(x * time_left for x in vsub(max_of_each_robot, robots))
            remaining_resources = vsub(resources, blueprint[i])
            normalized_resources = vmin(remaining_resources, max_useful_resources)
            expanded_resources = vadd(robots, normalized_resources)

            candidate = dfs(next_robots, expanded_resources, time_left - 1)
            options_explored += 1
            if candidate > best:
                best = candidate

        if options_explored < 4:
            max_useful_resources = tuple(x * time_left for x in vsub(max_of_each_robot, robots))
            # remaining_resources = vsub(resources, blueprint[i])
            remaining_resources = resources
            normalized_resources = vmin(remaining_resources, max_useful_resources)
            expanded_resources = vadd(robots, normalized_resources)
            candidate = dfs(robots, expanded_resources, time_left - 1)
            if candidate > best:
                best = candidate
        return best

    return dfs()


def part1():
    blueprints = parse()

    def it():
        for bp_number, blueprint in tqdm(blueprints.items()):
            geodes = benchmark_blueprint(blueprint)
            score = bp_number * geodes
            debug_print(f"{bp_number=}, {geodes=} {score=}")
            yield score

    return sum(it())


def benchmark_blueprint2(blueprint: list[list[int, ...], ...]):
    max_of_each_robot = list(map(max, zip(*blueprint)))
    max_of_each_robot[-1] = inf
    max_of_each_robot = tuple(max_of_each_robot)

    @cache
    def dfs(robots=(1, 0, 0, 0), resources=(0, 0, 0, 0), time_left=32):
        if time_left == 0:
            return resources[-1]
        best = 0
        options_explored = 0
        for i in range(4):
            # don't build what you can't afford
            if not vlte(blueprint[i], resources):
                continue
            # don't produce more than you can consume
            if robots[i] == max_of_each_robot[i]:
                continue
            next_robots = list(robots)
            next_robots[i] += 1
            next_robots = tuple(next_robots)

            max_useful_resources = tuple(x * time_left for x in vsub(max_of_each_robot, robots))
            remaining_resources = vsub(resources, blueprint[i])
            normalized_resources = vmin(remaining_resources, max_useful_resources)
            expanded_resources = vadd(robots, normalized_resources)

            candidate = dfs(next_robots, expanded_resources, time_left - 1)
            options_explored += 1
            if candidate > best:
                best = candidate

        if options_explored < 4:
            max_useful_resources = tuple(x * time_left for x in vsub(max_of_each_robot, robots))
            # remaining_resources = vsub(resources, blueprint[i])
            remaining_resources = resources
            normalized_resources = vmin(remaining_resources, max_useful_resources)
            expanded_resources = vadd(robots, normalized_resources)
            candidate = dfs(robots, expanded_resources, time_left - 1)
            if candidate > best:
                best = candidate
        return best

    return dfs()


def part2():
    blueprints = parse()

    def it():
        for bp_number, blueprint in tqdm(list(blueprints.items())[:3]):
            geodes = benchmark_blueprint2(blueprint)
            debug_print(f"{bp_number=}, {geodes=}")
            yield geodes
    return reduce(operator.mul, it())


if __name__ == "__main__":
    # benchmark(part1)
    benchmark(part2)
