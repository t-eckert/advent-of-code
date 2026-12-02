# --- Day 2: Fulminating Farmland ---
# https://adventofcode.com/2026/day/2

from collections import Counter

points = "roygbv"


class Waypoints:
    # Encapsulates the movement between a fixed set of repeating waypoints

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
    waypoints = Waypoints(points, "r")
    return sum(waypoints.move_to(color) for color in puzzle)


def part_2(puzzle: str) -> int:
    waypoints = Waypoints(points, "r")
    return sum(waypoints.move_to(color) for color in reorder(puzzle))


def reorder(prg: str) -> str:
    """
    The most effecient ordering is always rvbgyo. We don't need to do a pairwise comparison.
    We just count them up and create the optimal path.
    """

    counter = Counter(prg)

    return "".join(
        color * (counter.get(color) or 1) for color in "rvbgyo" if counter.get(color)
    )
