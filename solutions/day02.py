"""Day 2: Fulminating Farmland

https://adventofcode.com/2026/day/2

Approach: only the robot's position in the 6-color cycle matters. Part 1 sums
(target - position) % 6 per instruction, using 6 when it lands on the same color.
Part 2 is greedy: count the colors, and at each step use the available color
with the largest distance (6 down to 1).
"""

from collections import Counter


CORES = "roygbv"

def parse(text: str):
    return text.strip()

def part1(program):
    position = 0
    total = 0

    for color in program:
        target = CORES.index(color)
        distance = (target - position) % len(CORES)

        if distance == 0:
            distance = len(CORES)

        total += distance
        position = target

    return total


def part2(program):
    remaining = Counter(program)
    position = 0
    total = 0

    for _ in range(len(program)):
        
        for distance in range(len(CORES), 0, -1):
            color = CORES[(position + distance) % len(CORES)]

            if remaining[color] > 0:
                remaining[color] -= 1
                total += distance
                position = CORES.index(color)

                break

    return total
