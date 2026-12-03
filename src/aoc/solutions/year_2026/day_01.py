# --- Day 1: Dusty Shed ---
# adventofcode.com/2026/day/1

import math

from collections import Counter


def part_1(puzzle: str) -> int:
    most_common_three_ids = [
        x[0] for x in Counter(int(i) for i in puzzle.splitlines()).most_common(3)
    ]
    return math.prod(most_common_three_ids)


def part_2(puzzle: str) -> int:
    least_common_three_ids = [
        x[0] for x in Counter(int(i) for i in puzzle.splitlines()).most_common()[-3:]
    ]
    return math.prod(least_common_three_ids)
