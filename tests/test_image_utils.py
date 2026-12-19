"""Tests for binarization, cropping and rescaling helpers."""

import numpy as np
import pytest

from src.image_utils import (
    auto_crop,
    auto_crop_img_list,
    binarize,
    compute_bbox,
    rescale_img_list,
)


def make_structured_img():
    """Bright background with a dark square at rows 5:10, cols 10:20."""
    img = np.full((20, 30), 0.9)
    img[5:10, 10:20] = 0.1
    return img


def test_binarize_selects_dark_region():
    img = make_structured_img()
    binary = binarize(img)
    assert binary.sum() == 50
    assert binary[5:10, 10:20].all()
    assert not binary[:5, :].any()


def test_binarize_factor():
    img = make_structured_img()
    # A factor < 1 lowers the threshold below the dark value: nothing selected.
    assert binarize(img, factor=0.5).sum() == 0
    assert np.array_equal(binarize(img, factor=1.0), binarize(img))


def test_compute_bbox():
    img = make_structured_img()
    # PIL bounding box: (left, upper, right, lower).
    assert compute_bbox(img) == (10, 5, 20, 10)


def test_auto_crop():
    img = make_structured_img()
    cropped = auto_crop(img)
    assert cropped.shape == (5, 10)
    assert np.allclose(cropped, 0.1)


def test_auto_crop_empty_image_raises():
    with pytest.raises(AssertionError):
        auto_crop(np.zeros((4, 4)))


def test_auto_crop_img_list():
    img = make_structured_img()
    cropped = auto_crop_img_list([img, img])
    assert len(cropped) == 2
    assert all(c.shape == (5, 10) for c in cropped)


def test_rescale_img_list():
    rescaled = rescale_img_list([np.zeros((4, 4)), np.ones((4, 4))], 2.0)
    assert [img.shape for img in rescaled] == [(8, 8), (8, 8)]
