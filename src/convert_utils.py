"""Convert raw sprite indices into human-readable symbols."""

import math


def convert_sprite_abscissa_to_index(sprite_abscissa: float, block_width: int) -> int:
    """Map the x-coordinate of a template-match peak to a sprite index."""
    sprite_index = math.floor(sprite_abscissa / block_width)
    return sprite_index


def convert_parsed_sprite(sprite_index: int, symbols: list[str]) -> str:
    return symbols[sprite_index]


def convert_parsed_puzzle(parsed_puzzle: list[int], symbols: list[str]) -> list[str]:
    return [convert_parsed_sprite(index, symbols) for index in parsed_puzzle]


def convert_all_parsed_puzzles(
    all_parsed_puzzles: list[list[int]], symbols: list[str]
) -> list[list[str]]:
    return [convert_parsed_puzzle(puzzle, symbols) for puzzle in all_parsed_puzzles]
