"""Analyze patterns in the archived Dungleon solutions.

Run:
    python analyze_solutions.py            # full report on "seen" solutions
    python analyze_solutions.py --all      # use data/solutions.md instead
"""

import argparse
from collections import Counter

from src.data_utils import (
    get_fname_for_character_markdown,
    get_fname_for_seen_solution_markdown,
    get_fname_for_solution_markdown,
)
from src.letter_utils import encode_all_solutions
from src.load_utils import load_txt


def load_solutions(fname: str) -> list[list[str]]:
    """Load solutions as a list of 5-element shortcode lists."""
    lines = load_txt(fname, verbose=False)
    return [line.split() for line in lines if line]


def character_frequency(solutions: list[list[str]]) -> Counter:
    return Counter(char for sol in solutions for char in sol)


def positional_frequency(solutions: list[list[str]], width: int = 5) -> list[Counter]:
    return [Counter(sol[pos] for sol in solutions) for pos in range(width)]


def pair_frequency(solutions: list[list[str]]) -> Counter:
    """Count co-occurring (unordered) character pairs within each solution."""
    pairs: Counter = Counter()
    for sol in solutions:
        for i in range(len(sol)):
            for j in range(i + 1, len(sol)):
                pairs[tuple(sorted((sol[i], sol[j])))] += 1
    return pairs


def adjacent_frequency(solutions: list[list[str]]) -> Counter:
    """Count ordered adjacent character pairs (positions i, i+1)."""
    adjacent: Counter = Counter()
    for sol in solutions:
        for i in range(len(sol) - 1):
            adjacent[(sol[i], sol[i + 1])] += 1
    return adjacent


def main(use_all: bool = False) -> None:
    fname = (
        get_fname_for_solution_markdown() if use_all else get_fname_for_seen_solution_markdown()
    )
    solutions = load_solutions(fname)
    chars = load_txt(get_fname_for_character_markdown(), verbose=False)

    print(f"Solutions analyzed ({fname}): {len(solutions)}")
    print(f"Characters ({len(chars)}): {' '.join(chars)}\n")

    print("== Character frequency (overall) ==")
    for char, count in character_frequency(solutions).most_common():
        print(f"  {char}  {count:4d}  {'#' * (count // 5)}")

    print("\n== Positional frequency (top 5 per position) ==")
    for pos, counter in enumerate(positional_frequency(solutions), start=1):
        top = ", ".join(f"{c}:{n}" for c, n in counter.most_common(5))
        print(f"  pos {pos}: {top}")

    with_dupes = sum(1 for sol in solutions if len(set(sol)) < len(sol))
    print(f"\nSolutions containing at least one duplicate: {with_dupes}/{len(solutions)}")

    print("\n== Top 10 co-occurring pairs ==")
    for pair, count in pair_frequency(solutions).most_common(10):
        print(f"  {pair[0]} + {pair[1]}  {count:4d}")

    print("\n== Top 10 adjacent (ordered) pairs ==")
    for pair, count in adjacent_frequency(solutions).most_common(10):
        print(f"  {pair[0]} -> {pair[1]}  {count:4d}")

    print("\n== Letter-encoded solutions (first 10) ==")
    for code in encode_all_solutions(solutions[:10]):
        print(f"  {code}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--all",
        action="store_true",
        help="analyze data/solutions.md instead of data/solutions.seen.md",
    )
    args = parser.parse_args()
    main(use_all=args.all)
