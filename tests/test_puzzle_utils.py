"""Tests for puzzle element extraction on a synthetic screenshot."""

import numpy as np

from src.config import ELEMENT_OFFSET, ELEMENT_WIDTH
from src.puzzle_utils import extract_puzzle_elements


def make_puzzle_img(num_elements=5):
    """Noise image, so auto-crop keeps the full frame (deterministic seed)."""
    rng = np.random.default_rng(42)
    width = num_elements * ELEMENT_WIDTH + (num_elements - 1) * ELEMENT_OFFSET
    return rng.integers(0, 256, (ELEMENT_WIDTH, width), dtype=np.uint8)


def test_extract_puzzle_elements():
    img = make_puzzle_img()
    elements = extract_puzzle_elements(img, trim_sprites=False, verbose=False)
    assert len(elements) == 5
    stride = ELEMENT_WIDTH + ELEMENT_OFFSET
    for i, element in enumerate(elements):
        assert element.shape == (ELEMENT_WIDTH, ELEMENT_WIDTH)
        assert np.array_equal(element, img[:, i * stride : i * stride + ELEMENT_WIDTH])


def test_extract_puzzle_elements_with_scaling():
    img = make_puzzle_img()
    elements = extract_puzzle_elements(img, trim_sprites=False, scale=0.5, verbose=False)
    expected_shape = (ELEMENT_WIDTH // 2, ELEMENT_WIDTH // 2)
    assert all(element.shape == expected_shape for element in elements)


def test_extract_puzzle_elements_with_trimming():
    img = make_puzzle_img()
    elements = extract_puzzle_elements(img, trim_sprites=True, verbose=False)
    assert len(elements) == 5
    # Noise fills each element, so trimming keeps the full element shape.
    assert all(element.shape == (ELEMENT_WIDTH, ELEMENT_WIDTH) for element in elements)
