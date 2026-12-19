"""Suggest the best Dungleon starter guesses from the archived solutions.

Guesses are ranked by expected information gain: the entropy (in bits) of
the feedback they produce over the archived solutions.  See
`src/guess_utils.py` for details.

Run:
    python suggest_starter_guesses.py            # uses data/solutions.seen.md
    python suggest_starter_guesses.py --all      # uses data/solutions.md
    python suggest_starter_guesses.py --top 20   # show more guesses
"""

import argparse

from analyze_solutions import load_solutions
from src.data_utils import (
    get_fname_for_character_markdown,
    get_fname_for_seen_solution_markdown,
    get_fname_for_solution_markdown,
)
from src.guess_utils import GUESS_LENGTH, rank_starter_guesses, solutions_to_indices
from src.letter_utils import encode_solution
from src.load_utils import load_txt


def main(use_all: bool = False, top: int = 10) -> None:
    fname = (
        get_fname_for_solution_markdown()
        if use_all
        else get_fname_for_seen_solution_markdown()
    )
    solutions = load_solutions(fname)
    characters = load_txt(get_fname_for_character_markdown(), verbose=False)

    indexed_solutions = solutions_to_indices(solutions, characters, width=GUESS_LENGTH)
    ranked_guesses = rank_starter_guesses(
        indexed_solutions, num_characters=len(characters), top=top
    )

    print(f"Solutions analyzed ({fname}): {len(solutions)}")
    print(f"\n== Top {len(ranked_guesses)} starter guesses by expected information gain ==")
    for rank, (guess_indices, gain) in enumerate(ranked_guesses, start=1):
        guess = [characters[index] for index in guess_indices]
        code = encode_solution(guess)
        print(f"  {rank:2}. {' '.join(guess)}  [{code}]  {gain:.3f} bits")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--all",
        action="store_true",
        help="use data/solutions.md instead of data/solutions.seen.md",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=10,
        help="number of guesses to display (default: 10)",
    )
    args = parser.parse_args()
    main(use_all=args.all, top=args.top)
