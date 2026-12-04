"""
The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

1 square

#...#
.....
.....
.....
#...#


.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

2 squares

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

5 squares

#.#.#
.....
#.#.#
.....
#.#.#

30 squares

#####
#####
#####
#####
#####

How many squares does my map contain?


I feel like the way this is presented is hinting at subdividing the full map into subsquares. I could get all possible squares and easily verify them. Or I could have more complex verification that travels "through" the map.

I don't have to copy every square into a new buffer. I was originally worried about the space taken up by copying them. I do have to check every square with time complexity. There's no way to do this less than O(n^2) because it's a 2-dimensional space.

Begin at 0,1,0,1. Expand to 0,n,0,n. (is the input a square? yes)

Then, 1,2,1,2. Expand to 1,n-1,1,n-1

Continue.

i,i+1,i,i+1

This can be done iteratively or recursively.

Recursive is less code.
"""

import math

from aoc import utils

from dataclasses import dataclass


def part_1(puzzle: str) -> int:
    forest = [[loc for loc in row] for row in puzzle.splitlines()]

    sqrs = 0
    for y, row in enumerate(forest[:-1]):
        for x, loc in enumerate(row[:-1]):
            if loc == "#":
                for side in range(1, len(forest) - max(x, y)):
                    crns = corners(forest, x, y, side)
                    if all(c == "#" for c in crns):
                        sqrs += 1

    return sqrs


def corners(forest: list[list[str]], origin_x: int, origin_y: int, side: int) -> list:
    return [
        forest[origin_y][origin_x],
        forest[origin_y][origin_x + side],
        forest[origin_y + side][origin_x],
        forest[origin_y + side][origin_x + side],
    ]


def part_2(puzzle: str) -> int:
    trees = {
        Point(x, y)
        for y, row in enumerate(puzzle.splitlines())
        for x, c in enumerate(row)
        if c == "#"
    }

    print(trees)

    return -1


@dataclass
class Point:
    x: int
    y: int

    def __hash__(self):
        return hash((self.x, self.y))


def distance(p1: Point, p2: Point) -> float:
    return math.sqrt(math.pow((p1.x - p2.x), 2) + math.pow((p1.y - p2.y), 2))


tests = [
    [
        """#...#
.....
.....
.....
#...#""",
        1,
    ],
    [
        """.#...
....#
.....
#....
...#.""",
        1,
    ],
    """..#..
.....
#...#
.....
..#..""",
    [
        """....#..
.......
#......
.......
......#
.......
..#....""",
        1,
    ],
]

for test in tests:
    print("==test==")
    print("given")
    print(test[0])
    print("expected")
    print(test[1])
    print("received")
    assert utils.tee(part_2(test[0])) == test[1]
