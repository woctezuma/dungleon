"""Tests for the letter <-> character encoding."""

import pytest

from src.letter_utils import (
    decode_solution,
    encode_all_solutions,
    encode_solution,
    load_char_to_letter,
    load_letter_to_char,
)


def test_letter_char_counts_match():
    letter_to_char = load_letter_to_char()
    assert len(letter_to_char) == 20
    # Round-trip: every letter maps to a unique character and back.
    char_to_letter = load_char_to_letter()
    assert len(char_to_letter) == 20
    for letter, char in letter_to_char.items():
        assert char_to_letter[char] == letter


def test_known_mappings():
    # The first three letters map to the first three (alphabetical) characters.
    letter_to_char = load_letter_to_char()
    assert letter_to_char["A"] == ":ar:"
    assert letter_to_char["B"] == ":ba:"
    assert letter_to_char["C"] == ":ch:"
    # NB: the 4th letter is E (not D), so :co: -> "E" and :dr: -> "D".
    assert letter_to_char["E"] == ":co:"
    assert letter_to_char["D"] == ":dr:"


def test_encode_decode_round_trip():
    solution = [":ar:", ":ch:", ":ba:", ":ba:", ":wi:"]
    code = encode_solution(solution)
    assert code == "ACBBX"  # :wi: is the 19th character -> letter "X"
    assert decode_solution(code) == solution


def test_encode_all_solutions():
    solutions = [[":ar:", ":ch:", ":ba:", ":ba:", ":wi:"], [":zo:", ":zo:", ":sk:", ":ne:", ":ty:"]]
    codes = encode_all_solutions(solutions)
    assert codes == ["ACBBX", "ZZSNR"]  # :ty: -> "R", :sk: -> "S", :ne: -> "N", :zo: -> "Z"
