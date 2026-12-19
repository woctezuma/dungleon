"""Tests for sprite-index conversion helpers."""

from src.convert_utils import (
    convert_all_parsed_puzzles,
    convert_parsed_puzzle,
    convert_parsed_sprite,
    convert_sprite_abscissa_to_index,
)

SYMBOLS = [":ar:", ":ba:", ":ch:", ":co:"]


def test_abscissa_to_index():
    # Block width 10: x in [0,10) -> 0, [10,20) -> 1, etc.
    assert convert_sprite_abscissa_to_index(0, 10) == 0
    assert convert_sprite_abscissa_to_index(9.9, 10) == 0
    assert convert_sprite_abscissa_to_index(10, 10) == 1
    assert convert_sprite_abscissa_to_index(35, 10) == 3


def test_convert_sprite_and_puzzle():
    assert convert_parsed_sprite(2, SYMBOLS) == ":ch:"
    assert convert_parsed_puzzle([0, 1, 2, 3], SYMBOLS) == [":ar:", ":ba:", ":ch:", ":co:"]


def test_convert_all():
    parsed = [[0, 1], [2, 3]]
    assert convert_all_parsed_puzzles(parsed, SYMBOLS) == [
        [":ar:", ":ba:"],
        [":ch:", ":co:"],
    ]
