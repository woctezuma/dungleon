"""Tests for sprite loading (uses the checked-in data/characters.png)."""

import pytest

from src.config import TRIMMED_KNIGHT_PUZZLE_WIDTH, TRIMMED_KNIGHT_SPRITE_WIDTH
from src.data_utils import get_fname_for_character_markdown
from src.load_utils import load_txt
from src.sprite_utils import (
    get_rescale_factor,
    load_sprites_as_img,
    load_sprites_as_img_list,
)

NUM_CHARACTERS = len(load_txt(get_fname_for_character_markdown(), verbose=False))


def test_get_rescale_factor():
    assert get_rescale_factor() == pytest.approx(
        TRIMMED_KNIGHT_PUZZLE_WIDTH / TRIMMED_KNIGHT_SPRITE_WIDTH
    )
    assert get_rescale_factor() > 1


def test_load_sprites_as_img():
    img = load_sprites_as_img(as_gray=True, scale=1.0)
    # Square sprites placed side by side: width = height * num characters.
    assert img.shape[1] == img.shape[0] * NUM_CHARACTERS


def test_load_sprites_as_img_list():
    sprites = load_sprites_as_img_list(as_gray=True, trim_sprites=False, scale=1.0)
    assert len(sprites) == NUM_CHARACTERS
    assert all(sprite.shape == (64, 64) for sprite in sprites)


def test_load_sprites_as_img_list_trimmed():
    sprites = load_sprites_as_img_list(as_gray=True, trim_sprites=True, scale=1.0)
    assert len(sprites) == NUM_CHARACTERS
