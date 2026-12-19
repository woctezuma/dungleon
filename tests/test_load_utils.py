"""Tests for text and image loaders."""

import numpy as np
from PIL import Image

from src.load_utils import load_img, load_txt


def test_load_txt_strips_lines(tmp_path):
    fname = tmp_path / "sample.txt"
    fname.write_text("  alpha  \nbeta\n\n gamma ", encoding="utf8")
    assert load_txt(str(fname), verbose=False) == ["alpha", "beta", "", "gamma"]


def test_load_txt_verbose_prints(tmp_path, capsys):
    fname = tmp_path / "sample.txt"
    fname.write_text("alpha\nbeta\n", encoding="utf8")
    load_txt(str(fname), verbose=True)
    assert "alpha" in capsys.readouterr().out


def test_load_img_as_gray(tmp_path):
    fname = tmp_path / "img.png"
    Image.fromarray(np.arange(16, dtype=np.uint8).reshape(4, 4)).save(fname)
    img = load_img(str(fname), as_gray=True)
    assert img.shape == (4, 4)


def test_load_img_color(tmp_path):
    fname = tmp_path / "img.png"
    Image.fromarray(np.zeros((4, 4, 3), dtype=np.uint8)).save(fname)
    img = load_img(str(fname), as_gray=False)
    assert img.shape == (4, 4, 3)
