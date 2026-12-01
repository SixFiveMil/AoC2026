from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
from typing import Callable, Iterable


EXAMPLE_INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

PartSolver = Callable[[list[int]], int]


def parse_ids(lines: Iterable[str]) -> list[int]:
    ids: list[int] = []
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        ids.append(int(line))
    return ids


def load_ids(input_path: Path) -> list[int]:
    return parse_ids(input_path.read_text(encoding="utf-8").splitlines())


def top_n_ids_by_frequency(ids: list[int], n: int) -> list[int]:
    counts = Counter(ids)
    if len(counts) < n:
        raise ValueError(f"Need at least {n} distinct IDs; found {len(counts)}.")
    ranked = sorted(counts.items(), key=lambda entry: (-entry[1], -entry[0]))
    return [value for value, _ in ranked[:n]]


def bottom_n_ids_by_frequency(ids: list[int], n: int) -> list[int]:
    counts = Counter(ids)
    if len(counts) < n:
        raise ValueError(f"Need at least {n} distinct IDs; found {len(counts)}.")
    ranked = sorted(counts.items(), key=lambda entry: (entry[1], entry[0]))
    return [value for value, _ in ranked[:n]]


def multiply(values: Iterable[int]) -> int:
    product = 1
    for value in values:
        product *= value
    return product


def solve_part1(ids: list[int]) -> int:
    return multiply(top_n_ids_by_frequency(ids, n=3))


def solve_part2(ids: list[int]) -> int:
    return multiply(bottom_n_ids_by_frequency(ids, n=3))


SOLVERS: dict[int, PartSolver] = {
    1: solve_part1,
    2: solve_part2,
}


def run_self_test() -> None:
    sample_ids = parse_ids(EXAMPLE_INPUT.splitlines())

    part1_expected = 186_276
    part1_result = solve_part1(sample_ids)
    if part1_result != part1_expected:
        raise AssertionError(
            f"Part 1 sample failed: expected {part1_expected}, got {part1_result}."
        )

    part2_expected = 193_050
    part2_result = solve_part2(sample_ids)
    if part2_result != part2_expected:
        raise AssertionError(
            f"Part 2 sample failed: expected {part2_expected}, got {part2_result}."
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 1 solver")
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).with_name("input.txt"),
        help="Path to input file (default: Day1/input.txt).",
    )
    parser.add_argument(
        "--part",
        type=int,
        choices=sorted(SOLVERS.keys()),
        default=1,
        help="Puzzle part to solve.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run the sample check before solving.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.self_test:
        run_self_test()

    ids = load_ids(args.input)
    answer = SOLVERS[args.part](ids)
    print(answer)


if __name__ == "__main__":
    main()
