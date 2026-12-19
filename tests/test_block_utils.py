"""Tests for block extraction helpers."""

import numpy as np

from src.block_utils import extract_square_blocks, extract_tiled_elements


def test_extract_square_blocks_2d():
    img = np.arange(32).reshape(4, 8)
    blocks = extract_square_blocks(img)
    assert blocks.shape == (2, 4, 4)
    assert np.array_equal(blocks[0], img[:, :4])
    assert np.array_equal(blocks[1], img[:, 4:])


def test_extract_square_blocks_3d_single_block():
    img = np.arange(12).reshape(2, 2, 3)
    blocks = extract_square_blocks(img)
    assert np.array_equal(blocks, img)


def test_extract_tiled_elements():
    img = np.arange(24).reshape(4, 6)
    elements = extract_tiled_elements(img, element_width=2, element_offset=1)
    assert len(elements) == 2
    assert np.array_equal(elements[0], img[:, 0:2])
    assert np.array_equal(elements[1], img[:, 3:5])


def test_extract_tiled_elements_truncated_last_element():
    # Width 7 with stride 3 -> ceil(7/3) = 3 elements, the last one truncated.
    img = np.arange(28).reshape(4, 7)
    elements = extract_tiled_elements(img, element_width=2, element_offset=1)
    assert len(elements) == 3
    assert np.array_equal(elements[2], img[:, 6:7])
