"""Tests for template matching against a synthetic sprite sheet."""

import numpy as np

from src.match_utils import match_all_puzzles, match_puzzle, match_puzzle_element


def make_sprites():
    """Two 4x4 sprites side by side: an arange pattern and its vertical flip."""
    sprites = np.zeros((4, 8))
    sprites[:, :4] = np.arange(16).reshape(4, 4)
    sprites[:, 4:] = np.arange(16).reshape(4, 4)[::-1]
    return sprites


def test_match_puzzle_element():
    sprites = make_sprites()
    template_a = sprites[:, :4].copy()
    template_b = sprites[:, 4:].copy()
    assert match_puzzle_element(sprites, template_a) == 0
    assert match_puzzle_element(sprites, template_b) == 1


def test_match_puzzle_element_explicit_block_width():
    sprites = make_sprites()
    template_b = sprites[:, 4:].copy()
    assert match_puzzle_element(sprites, template_b, block_width=4) == 1


def test_match_puzzle():
    sprites = make_sprites()
    puzzle = [sprites[:, :4].copy(), sprites[:, 4:].copy()]
    assert match_puzzle(sprites, puzzle) == [0, 1]


def test_match_all_puzzles_accepts_generator():
    sprites = make_sprites()
    template_a = sprites[:, :4].copy()
    template_b = sprites[:, 4:].copy()
    puzzles = (p for p in [[template_a, template_b], [template_b, template_a]])
    assert match_all_puzzles(sprites, puzzles) == [[0, 1], [1, 0]]
