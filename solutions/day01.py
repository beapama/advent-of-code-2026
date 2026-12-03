"""Day 1: Dusty Shed

https://adventofcode.com/2026/day/1

Approach: count how often each ID appears with a dict, then sort the
(id, count) pairs by count. Part 1 multiplies the 3 most common IDs,
part 2 the 3 least common.
"""
from math import prod

def parse(text: str):
    return [int(linha) for linha in text.strip().splitlines()]


def part1(num):
    count = {}
    for x in num:
        count[x] = count.get(x, 0) + 1

    top3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]
    
    return prod(x for x, _ in top3)


def part2(num):
    count = {}
    for x in num:
        count[x] = count.get(x, 0) + 1

    top3 = sorted(count.items(), key=lambda x: x[1], reverse=False)[:3]
    
    return prod(x for x, _ in top3)
