"""Day 3: Foggy Forest

https://adventofcode.com/2026/day/3

Approach: part 1 uses each tree as the top-left corner and checks the other
three corners for every size that fits. Part 2 also allows rotated squares:
treat every pair of trees (a, b) as a side, rotate the step a -> b by 90 degrees
to find the other two corners, look them up in a set of trees, and divide the
count by 4 because each square is found once per side.
"""


def parse(text: str):
    return text.strip().splitlines()


def part1(grid):
    h = len(grid)
    w = len(grid[0])
    total = 0

    for line in range(h):
        for col in range(w):
            if grid[line][col] != "#":
                continue

            for d in range(1, min(h - line, w - col)):
                if (
                    grid[line + d][col + d] == "#"
                    and grid[line + d][col] == "#"
                    and grid[line][col + d] == "#"
                ):
                    total += 1

    return total


def part2(grid):
    trees = set()
    for line in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[line][col] == "#":
                trees.add((line, col))

    total = 0

    for a in trees:
        for b in trees:
            if a == b:
                continue

            down = b[0] - a[0]
            right = b[1] - a[1]

            c = (b[0] + right, b[1] - down)
            d = (a[0] + right, a[1] - down)

            if c in trees and d in trees:
                total += 1

    return total // 4
