import pytest

from aoc import read_input
from solutions import day02 as day

# Save the example from the puzzle page to inputs/day02_example.txt
# (git-ignored) and fill in the expected answers below.
EXAMPLE = read_input(2, example=True)
PART1_EXAMPLE = 16
PART2_EXAMPLE = None


@pytest.mark.skipif(EXAMPLE is None or PART1_EXAMPLE is None, reason="example not set")
def test_part1_example():
    assert day.part1(day.parse(EXAMPLE)) == PART1_EXAMPLE


@pytest.mark.skipif(EXAMPLE is None or PART2_EXAMPLE is None, reason="example not set")
def test_part2_example():
    assert day.part2(day.parse(EXAMPLE)) == PART2_EXAMPLE


@pytest.mark.parametrize(
    "program, expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1_other_examples(program, expected):
    assert day.part1(day.parse(program)) == expected


@pytest.mark.parametrize(
    "program, expected",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2_examples(program, expected):
    assert day.part2(day.parse(program)) == expected
