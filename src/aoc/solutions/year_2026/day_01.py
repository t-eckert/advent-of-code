"""
Six more types of things.
Each labeled with an ID number
Identify the three most common IDs in the list

IDs are not in order

Could use a map -> faster inserts
Could use a list that gets sorted faster at the end.
Slower to insert.
Could transform the map when we sort by counts.
Sorting a dictionary by its values.

"""


def tallymap(
    tally: dict[object, int], reverse: bool = False
) -> list[tuple[int, object]]:
    """transforms dictionaries of tallies into a sorted list by their values"""
    return sorted(((count, key) for key, count in tally.items()), reverse=reverse)


def part_1(puzzle: str) -> int:
    n = 3

    counts = dict()

    # Come back and simplify this
    for line in puzzle.splitlines():
        i = int(line)
        if not counts.get(i):
            counts[i] = 1
        else:
            counts[i] = counts[i] + 1

    print(counts)

    # Invert to (count, i)
    # Pull this out as "tallymap"
    tally = []
    for i, count in counts.items():
        tally.append((count, i))
    print(tally)

    # Sort the tally
    sorted_tally = sorted(tally, reverse=True)
    print(sorted_tally)

    top_n = sorted_tally[:n]
    product = 1
    for t in top_n:
        product *= t[1]

    return product


def part_2(puzzle: str) -> int:
    n = 3

    counts = dict()

    # Come back and simplify this
    for line in puzzle.splitlines():
        i = int(line)
        if not counts.get(i):
            counts[i] = 1
        else:
            counts[i] = counts[i] + 1

    print(counts)

    # Invert to (count, i)
    # Pull this out as "tallymap"
    tally = []
    for i, count in counts.items():
        tally.append((count, i))
    print(tally)

    # Sort the tally
    sorted_tally = sorted(tally)
    print(sorted_tally)

    top_n = sorted_tally[:n]
    product = 1
    for t in top_n:
        product *= t[1]

    return product


p = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

assert part_1(p) == 186276
