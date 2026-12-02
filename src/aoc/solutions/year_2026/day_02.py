from aoc.utils import tee

from collections import Counter


class Waypoints:
    points: str
    cursor: str

    def __init__(self, points: str, cursor: str) -> None:
        self.points = points
        self.cursor = cursor

    def move_to(self, color: str) -> int:
        # Moves the cursor to the next waypoint of the given color and returns
        # how far it traveled in that step.

        if self.cursor == color:
            return len(self.points)

        left, right = self.points.split(self.cursor)

        if color in right:
            self.cursor = color
            return len(right.split(color)[0]) + 1

        if color in left:
            self.cursor = color
            return len(left.split(color)[0]) + len(right) + 1

        return 0


def part_1(puzzle: str) -> int:
    points = "roygbv"
    waypoints = Waypoints(points, "r")

    travel = 0
    for color in puzzle:
        delta = waypoints.move_to(color)
        travel += delta
        print(f"robot travels distance {delta} to next {color} waypoint")

    print(travel)
    return travel


# def test_diff(initial, to) -> int:
#     points = "roygbv"
#     waypoints = Waypoints(points, initial)
#     return waypoints.move_to(to)
#
#
# assert tee(test_diff("b", "g")) == 5

prg_1 = "obbvb"
prg_2 = "roygbv"
prg_3 = "vbgyor"
prg_4 = "vvvvvv"

# assert part_1(prg_1) == 16
# assert part_1(prg_2) == 11
# assert part_1(prg_3) == 30
# assert part_1(prg_4) == 35

"""
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                              ^

v 5
b 5
g 5 : 4
y 5 : 3
o 5 : 2
r 5 : 1
"""

"""
The second part is a totally different problem entirely.
It's reordering the letters in a fixed pattern. There is always a clean way to order them.
"""


def part_2(puzzle: str) -> int:
    points = "roygbv"
    waypoints = Waypoints(points, "r")

    travel = 0
    for color in reorder(puzzle):
        delta = waypoints.move_to(color)
        travel += delta
        print(f"robot travels distance {delta} to next {color} waypoint")

    print(travel)
    return travel


prg_5 = "rybryb"
prg_6 = "vrvbvg"
prg_7 = "groovyyoyo"
prg_8 = "roygbvroygbvroygbv"


def reorder(prg: str) -> str:
    """
    The most effecient ordering is always rvbgyo. We don't need to do a pairwise comparison.
    We just count them up and create the optimal path.
    """

    counter = Counter(prg)
    print(counter)

    ordred = ""
    for color in "rvbgyo":
        if n := counter.get(color):
            ordred += color * n

    return ordred


assert reorder(prg_5) == "rrbbyy"
assert reorder(prg_6) == "rvvvbg"

assert part_2(prg_5) == 32
assert part_2(prg_6) == 33
assert part_2(prg_7) == 55
assert part_2(prg_8) == 103
