# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python. Days where I had AI assistance are noted in the table.

## Solutions

| Day | Puzzle | Main idea | Notes |
|----:|--------|-----------|-------|
| [01](solutions/day01.py) | Dusty Shed | Count IDs in a dict, sort by frequency | Part 2 takes the least common IDs instead of the most common.|
| [02](solutions/day02.py) | Fulminating Farmland | Modular arithmetic on a 6-color cycle | Part 2 is greedy: always pick the remaining color that moves the farthest. |
| [03](solutions/day03.py) | Foggy Forest | Grid scan for axis-aligned squares, then 90° vector rotation for tilted ones | Part 2 needs no square roots: each side is an integer step, and turning the corner swaps the two numbers and flips one sign. |
<!-- Add one row per day, e.g.:
| [01](solutions/day01.py) | Puzzle name | Two-pointer scan | Part 2 needed a set instead of a list |
-->

## Running

```bash
pip install -r requirements.txt

python aoc.py new 1           # create the solution and test files for a day
# paste your puzzle input into inputs/day01.txt
# and the puzzle's example into inputs/day01_example.txt
python aoc.py run 1           # run both parts and show timings
python -m pytest              # check solutions against the puzzle examples
```

Each solution exposes `parse`, `part1` and `part2`, so every day can be run and tested the same way.

Puzzle inputs and puzzle text are not included, [as requested by the Advent of Code creator](https://adventofcode.com/2026/about). To run a solution, save your own input from the puzzle page to `inputs/dayXX.txt`.
