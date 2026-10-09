import timeit

bet = "".join(chr(ord('a') + i) for i in range(52))
for i in range(1,len(bet)+1):
    substr = bet[:i]
    subset = set(substr)
    first_str = timeit.timeit(f"'a' in '{substr}'")
    last_str = timeit.timeit(f"'{substr[-1]}' in '{substr}'")
    not_str = timeit.timeit(f"'0' in '{substr}'")
    first_set = timeit.timeit(f"'a' in {subset}")
    last_set = timeit.timeit(f"'{substr[-1]}' in {subset}")
    not_set = timeit.timeit(f"'0' in {subset}")
    print(f"{i}: {first_str=} {first_set=} {last_str=} {last_set=} {not_str=} {not_set=}")
