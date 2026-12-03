"""Small helper CLI for Advent of Code 2026.

Usage:
    python aoc.py new 3      # create solutions/day03.py and tests/test_day03.py
    python aoc.py fetch 3    # download your input to inputs/day03.txt (needs AOC_SESSION)
    python aoc.py run 3      # run both parts on your input and show timings

Puzzle inputs are personal and must not be committed, so inputs/ is git-ignored.
"""

from __future__ import annotations

import argparse
import importlib
import os
import sys
import time
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).parent
INPUTS = ROOT / "inputs"
SOLUTIONS = ROOT / "solutions"
TESTS = ROOT / "tests"

# Advent of Code asks automated tools to identify themselves.
USER_AGENT = "github.com/beapama/advent-of-code-2026 (input fetcher)"

SOLUTION_TEMPLATE = '''"""Day {day}: <puzzle title>

https://adventofcode.com/{year}/day/{day}

Approach: <one or two lines on the idea behind the solution>
"""


def parse(text: str):
    return text.strip().splitlines()


def part1(data) -> int:
    raise NotImplementedError


def part2(data) -> int:
    raise NotImplementedError
'''

TEST_TEMPLATE = '''import pytest

from aoc import read_input
from solutions import day{day:02d} as day

# Save the example from the puzzle page to inputs/day{day:02d}_example.txt
# (git-ignored) and fill in the expected answers below.
EXAMPLE = read_input({day}, example=True)
PART1_EXAMPLE = None
PART2_EXAMPLE = None


@pytest.mark.skipif(EXAMPLE is None or PART1_EXAMPLE is None, reason="example not set")
def test_part1_example():
    assert day.part1(day.parse(EXAMPLE)) == PART1_EXAMPLE


@pytest.mark.skipif(EXAMPLE is None or PART2_EXAMPLE is None, reason="example not set")
def test_part2_example():
    assert day.part2(day.parse(EXAMPLE)) == PART2_EXAMPLE
'''


def input_path(day: int, example: bool = False) -> Path:
    suffix = "_example" if example else ""
    return INPUTS / f"day{day:02d}{suffix}.txt"


def read_input(day: int, example: bool = False) -> str | None:
    path = input_path(day, example)
    return path.read_text() if path.exists() else None


def load_session() -> str:
    session = os.environ.get("AOC_SESSION")
    env_file = ROOT / ".env"
    if not session and env_file.exists():
        for line in env_file.read_text().splitlines():
            key, _, value = line.partition("=")
            if key.strip() == "AOC_SESSION":
                session = value.strip()
    if not session:
        sys.exit("AOC_SESSION not set. Copy .env.example to .env and paste your session cookie.")
    return session


def cmd_new(day: int) -> None:
    files = {
        SOLUTIONS / f"day{day:02d}.py": SOLUTION_TEMPLATE.format(day=day, year=YEAR),
        TESTS / f"test_day{day:02d}.py": TEST_TEMPLATE.format(day=day),
    }
    for path, content in files.items():
        if path.exists():
            print(f"skip   {path.relative_to(ROOT)} (already exists)")
        else:
            path.write_text(content)
            print(f"create {path.relative_to(ROOT)}")


def cmd_fetch(day: int) -> None:
    path = input_path(day)
    if path.exists():
        print(f"{path.relative_to(ROOT)} already downloaded")
        return
    request = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={"Cookie": f"session={load_session()}", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request) as response:
        text = response.read().decode()
    INPUTS.mkdir(exist_ok=True)
    path.write_text(text)
    print(f"saved {path.relative_to(ROOT)}")


def cmd_run(day: int) -> None:
    text = read_input(day)
    if text is None:
        sys.exit(f"No input for day {day}. Run: python aoc.py fetch {day}")
    module = importlib.import_module(f"solutions.day{day:02d}")
    for name in ("part1", "part2"):
        start = time.perf_counter()
        try:
            answer = getattr(module, name)(module.parse(text))
        except NotImplementedError:
            print(f"{name}: not implemented yet")
            continue
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{name}: {answer}  ({elapsed:.1f} ms)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["new", "fetch", "run"])
    parser.add_argument("day", type=int)
    args = parser.parse_args()
    if not 1 <= args.day <= 25:
        sys.exit("day must be between 1 and 25")
    {"new": cmd_new, "fetch": cmd_fetch, "run": cmd_run}[args.command](args.day)


if __name__ == "__main__":
    main()
