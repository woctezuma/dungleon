"""Tests for the starter-guess ranking."""

import numpy as np
import pytest

from analyze_solutions import load_solutions
from src.data_utils import (
    get_fname_for_character_markdown,
    get_fname_for_seen_solution_markdown,
)
from src.guess_utils import (
    encode_solutions,
    feedback_codes,
    information_gain,
    rank_starter_guesses,
    solutions_to_indices,
)
from src.load_utils import load_txt


def test_solutions_to_indices():
    characters = [":ar:", ":ba:", ":ch:"]
    solutions = [[":ar:", ":ba:", ":ch:"], [":ch:", ":ch:", ":ar:"]]
    assert solutions_to_indices(solutions, characters) == [(0, 1, 2), (2, 2, 0)]


def test_solutions_to_indices_skips_unknown_characters(capsys):
    characters = [":ar:", ":ba:"]
    solutions = [[":ar:", ":ba:"], [":ar:", ":xx:"]]
    assert solutions_to_indices(solutions, characters) == [(0, 1)]
    assert "skipped 1" in capsys.readouterr().out


def test_solutions_to_indices_skips_invalid_width(capsys):
    characters = [":ar:", ":ba:"]
    solutions = [[":ar:", ":ba:"], [":ar:", ":ba:", ":ar:"]]
    assert solutions_to_indices(solutions, characters, width=2) == [(0, 1)]
    assert "skipped 1" in capsys.readouterr().out


def test_feedback_codes_all_exact():
    positions, masks = encode_solutions([(0, 1, 2, 3, 4)])
    codes = feedback_codes((0, 1, 2, 3, 4), positions, masks)
    # All 5 positions exact: sum(2 * 3**i for i in range(5)) = 242.
    assert codes.tolist() == [242]


def test_feedback_codes_misplaced_characters():
    positions, masks = encode_solutions([(0, 1, 2, 3, 4)])
    # Position 2 exact, other characters present but misplaced.
    codes = feedback_codes((4, 3, 2, 1, 0), positions, masks)
    assert codes.tolist() == [1 + 3 + 2 * 9 + 27 + 81]  # = 130


def test_feedback_codes_absent_character():
    positions, masks = encode_solutions([(0, 1, 2, 3, 4)])
    # Character 5 is absent; the four other positions are exact.
    codes = feedback_codes((0, 1, 2, 3, 5), positions, masks)
    assert codes.tolist() == [2 * (1 + 3 + 9 + 27)]  # = 80


def test_feedback_codes_duplicate_in_solution():
    positions, masks = encode_solutions([(0, 0, 2, 3, 4)])
    codes = feedback_codes((1, 2, 0, 3, 4), positions, masks)
    # pos 0: char 1 absent -> 0; pos 1: char 2 present but misplaced -> 1;
    # pos 2: char 0 present (twice) but misplaced -> 1; pos 3-4 exact -> 2.
    assert codes.tolist() == [3 + 9 + 2 * 27 + 2 * 81]  # = 228


def test_information_gain_zero_for_uniform_feedback():
    assert information_gain(np.array([7, 7, 7])) == 0.0


def test_information_gain_one_bit_for_two_equal_groups():
    assert information_gain(np.array([10, 20, 10, 20])) == pytest.approx(1.0)


def test_informative_guess_splits_archive():
    solutions = [(0, 1, 2, 3, 4)] * 5 + [(0, 1, 2, 3, 5)] * 5
    positions, masks = encode_solutions(solutions)
    codes = feedback_codes((0, 1, 2, 3, 4), positions, masks)
    assert information_gain(codes) == pytest.approx(1.0)


def test_uninformative_guess_merges_solutions():
    solutions = [(0, 1, 2, 3, 4)] * 5 + [(0, 1, 2, 3, 5)] * 5
    positions, masks = encode_solutions(solutions)
    # Character 6 never occurs: both solution types give the same feedback.
    codes = feedback_codes((0, 1, 2, 3, 6), positions, masks)
    assert len(set(codes.tolist())) == 1
    assert information_gain(codes) == 0.0


def test_rank_starter_guesses_properties():
    solutions = [(0, 1, 2, 3, 4)] * 5 + [(0, 1, 2, 3, 5)] * 5
    ranked = rank_starter_guesses(solutions, num_characters=7, top=5)
    assert len(ranked) == 5
    gains = [gain for _, gain in ranked]
    assert gains == sorted(gains, reverse=True)
    assert gains[0] == pytest.approx(1.0)
    for guess, _ in ranked:
        assert len(guess) == 5
        assert len(set(guess)) == 5  # distinct characters
        assert all(0 <= index < 7 for index in guess)


def test_rank_starter_guesses_on_archived_solutions():
    solutions = load_solutions(get_fname_for_seen_solution_markdown())
    characters = load_txt(get_fname_for_character_markdown(), verbose=False)
    indexed = solutions_to_indices(solutions, characters)

    ranked = rank_starter_guesses(indexed, num_characters=len(characters), top=5)

    assert len(ranked) == 5
    gains = [gain for _, gain in ranked]
    assert gains == sorted(gains, reverse=True)
    assert gains[0] > 1.0
