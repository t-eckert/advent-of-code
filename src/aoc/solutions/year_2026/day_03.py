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

from aoc import utils


def part_1(puzzle: str) -> int:
    forest = [[loc for loc in row] for row in puzzle.splitlines()]

    print(puzzle)
    print()

    sqrs = 0
    for x, row in enumerate(forest[:-1]):
        for y, loc in enumerate(row[:-1]):
            if loc == "#":
                inset = max(x, y)
                for side in range(inset + 1, len(forest) - inset):
                    crns = corners(forest, x, y, side)
                    print(x, y, side, crns)
                    if all(c == "#" for c in crns):
                        sqrs += 1

    return sqrs


def part_2(puzzle: str) -> int:
    return 2


def corners(forest: list[list[str]], origin_x: int, origin_y: int, side: int) -> list:
    return [
        forest[origin_x][origin_y],
        forest[origin_x][origin_y + side],
        forest[origin_x + side][origin_y],
        forest[origin_x + side][origin_y + side],
    ]


sqrct_1 = [
    """#...#
.....
.....
.....
#...#""",
    """.#..#
.....
.....
.#..#
.....""",
    """.....
.....
.##..
.##..
.....
""",
    """
#.###
.##.#
##.##
.#.#.
.##.#""",
]

for sq in sqrct_1:
    print("===================")
    assert utils.tee(part_1(sq)) == 1
