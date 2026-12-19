import math

import numpy as np
import skimage.util


def extract_square_blocks(img: np.ndarray) -> np.ndarray:
    h = img.shape[0]
    block_shape: tuple[int, ...]

    if len(img.shape) > 2:
        block_shape = (h, h, img.shape[2])
    else:
        block_shape = (h, h)

    blocks = skimage.util.view_as_blocks(img, block_shape).squeeze()

    return blocks


def extract_tiled_elements(
    img: np.ndarray, element_width: int, element_offset: int
) -> list[np.ndarray]:
    image_width = img.shape[1]
    element_stride = element_width + element_offset
    num_elements = math.ceil(image_width / element_stride)

    blocks = []

    for i in range(num_elements):
        w_start = element_stride * i
        w_end = w_start + element_width

        element = img[:, w_start:w_end]

        blocks.append(element)

    return blocks
