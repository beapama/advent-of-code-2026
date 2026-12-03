import pytest

from aoc import read_input
from solutions import day01 as day

# Save the example from the puzzle page to inputs/day01_example.txt
# (git-ignored) and fill in the expected answers below.
EXAMPLE = read_input(1, example=True)
PART1_EXAMPLE = 186276
PART2_EXAMPLE = 193050


@pytest.mark.skipif(EXAMPLE is None or PART1_EXAMPLE is None, reason="example not set")
def test_part1_example():
    assert day.part1(day.parse(EXAMPLE)) == PART1_EXAMPLE


@pytest.mark.skipif(EXAMPLE is None or PART2_EXAMPLE is None, reason="example not set")
def test_part2_example():
    assert day.part2(day.parse(EXAMPLE)) == PART2_EXAMPLE
