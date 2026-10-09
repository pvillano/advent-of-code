from utils import benchmark, get_day, extract_ints, DEBUG

test = """Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.
Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds."""


def parse(raw: str):
    return list(extract_ints(line) for line in raw.split("\n"))


def part1(raw: str):
    maxtime = 1000 if DEBUG else 2503

    def it():
        for speed, duration, rest in parse(raw):
            period = duration + rest
            full_periods, remainder = divmod(maxtime, period)
            if remainder < duration:
                score = full_periods * speed * duration + remainder * speed
            else:
                score = (full_periods + 1) * speed * duration
            yield score

    return max(it())


def part2(raw: str):
    maxtime = 1000 if DEBUG else 2503
    deer_stats = list(parse(raw))
    positions = [0] * len(deer_stats)
    points = [0] * len(deer_stats)
    for time in range(maxtime):
        for deer in range(len(deer_stats)):
            speed, duration, rest = deer_stats[deer]
            period = duration + rest
            if time % period < duration:
                positions[deer] += speed
        for deer in range(len(deer_stats)):
            if positions[deer] == max(positions):
                points[deer] += 1
    return max(points)


def main():
    raw = get_day(14, test)
    benchmark(part1, raw)
    benchmark(part2, raw)


if __name__ == "__main__":
    main()
