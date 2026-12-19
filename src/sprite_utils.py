import numpy as np
from skimage.transform import rescale

from src.block_utils import extract_square_blocks
from src.config import TRIMMED_KNIGHT_PUZZLE_WIDTH, TRIMMED_KNIGHT_SPRITE_WIDTH
from src.data_utils import get_fname_for_character_sprites
from src.image_utils import auto_crop_img_list, rescale_img_list
from src.load_utils import load_img


def get_rescale_factor() -> float:
    return TRIMMED_KNIGHT_PUZZLE_WIDTH / TRIMMED_KNIGHT_SPRITE_WIDTH


def load_sprites_as_img(as_gray: bool = True, scale: float = 1.0) -> np.ndarray:
    fname = get_fname_for_character_sprites()
    img: np.ndarray = load_img(fname, as_gray=as_gray)

    if scale != 1:
        print(f"Scaling aggregated sprites by a factor {scale:.2f}")
        img = rescale(img, scale)

    return img


def load_sprites_as_img_list(
    as_gray: bool = True, trim_sprites: bool = True, scale: float = 1.0
) -> list[np.ndarray]:
    img = load_sprites_as_img(as_gray=as_gray)
    sprites: list[np.ndarray] = list(extract_square_blocks(img))

    if trim_sprites:
        print("Trimming individual sprites.")
        sprites = auto_crop_img_list(sprites)

    if scale != 1:
        # NB: do not rescale() before extract_square_blocks(), or block shape might not divide the image shape!
        print(f"Scaling individual sprites by a factor {scale:.2f}")
        sprites = rescale_img_list(sprites, scale)

    return sprites
