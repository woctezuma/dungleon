"""Rank candidate starter guesses by expected information gain.

A guess produces, for each archived solution, a feedback pattern of 5
per-position states:
    2 = right character in the right place
    1 = right character in the wrong place
    0 = character absent from the solution
The *expected information gain* of a guess is the entropy (in bits) of the
feedback distribution over the archive: the more evenly a guess splits the
archived solutions into distinct feedback groups, the more is learned from
it.  Guesses are combinations of 5 distinct characters.
"""

import heapq
from itertools import combinations

import numpy as np

GUESS_LENGTH = 5
NUM_FEEDBACK_PATTERNS = 3**GUESS_LENGTH
_POW3 = 3 ** np.arange(GUESS_LENGTH)


def solutions_to_indices(
    solutions: list[list[str]], characters: list[str], width: int | None = None
) -> list[tuple[int, ...]]:
    """Map shortcode solutions to tuples of character indices.

    Solutions containing shortcodes absent from `characters`, or (when
    `width` is given) not exactly `width` characters long, are skipped with
    a warning (e.g. misparsed entries in the archived solutions).
    """
    char_to_index = {char: index for index, char in enumerate(characters)}
    indexed_solutions = []
    num_skipped = 0

    for solution in solutions:
        valid_width = width is None or len(solution) == width
        if valid_width and all(char in char_to_index for char in solution):
            indexed_solutions.append(tuple(char_to_index[char] for char in solution))
        else:
            num_skipped += 1

    if num_skipped:
        print(
            f"Warning: skipped {num_skipped} solution(s) "
            "with unknown characters or invalid length."
        )

    return indexed_solutions


def encode_solutions(
    solutions: list[tuple[int, ...]],
) -> tuple[np.ndarray, np.ndarray]:
    """Return (positions, masks): the (N, 5) index array and (N,) presence bitmasks."""
    positions = np.array(solutions, dtype=np.int64)
    masks = np.array(
        [sum(1 << index for index in set(solution)) for solution in solutions],
        dtype=np.int64,
    )
    return positions, masks


def feedback_codes(
    guess: tuple[int, ...], positions: np.ndarray, masks: np.ndarray
) -> np.ndarray:
    """Encode the feedback of `guess` against every solution as base-3 integers.

    Since guesses use distinct characters, a non-exact character is "present"
    iff it occurs anywhere in the solution.
    """
    guess_array = np.asarray(guess, dtype=np.int64)
    exact = positions == guess_array
    present = np.bitwise_and(np.right_shift(masks[:, None], guess_array), 1)
    states = np.where(exact, 2, present)
    return states @ _POW3


def information_gain(codes: np.ndarray) -> float:
    """Return the entropy (in bits) of the feedback distribution."""
    counts = np.bincount(codes, minlength=NUM_FEEDBACK_PATTERNS)
    probabilities = counts[counts > 0] / codes.shape[0]
    return float(-np.sum(probabilities * np.log2(probabilities)))


def rank_starter_guesses(
    solutions: list[tuple[int, ...]], num_characters: int = 20, top: int = 10
) -> list[tuple[tuple[int, ...], float]]:
    """Rank all C(num_characters, 5) distinct-character guesses by information gain."""
    positions, masks = encode_solutions(solutions)
    candidates = combinations(range(num_characters), GUESS_LENGTH)
    scored = (
        (guess, information_gain(feedback_codes(guess, positions, masks)))
        for guess in candidates
    )
    return heapq.nlargest(top, scored, key=lambda item: item[1])
