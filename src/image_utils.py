from collections.abc import Iterable

import numpy as np
import skimage.filters
from PIL import Image
from skimage.transform import rescale


def binarize(img: np.ndarray, factor: float = 1.0) -> np.ndarray:
    threshold = skimage.filters.threshold_otsu(img)
    binary_img = img < threshold * factor

    return binary_img


def compute_bbox(img: np.ndarray, factor: float = 1.0) -> tuple[int, int, int, int] | None:
    binary_img = binarize(img, factor=factor)
    bbox = Image.fromarray(binary_img).getbbox()

    return bbox


def auto_crop(img: np.ndarray, factor: float = 1.0) -> np.ndarray:
    bbox = compute_bbox(img, factor=factor)
    assert bbox is not None, "Cannot auto-crop an empty image."
    pil_img = Image.fromarray(img).crop(bbox)

    return np.array(pil_img)


def auto_crop_img_list(img_list: Iterable[np.ndarray]) -> list[np.ndarray]:
    cropped_img_list = []

    for img in img_list:
        cropped_img = auto_crop(img)
        cropped_img_list.append(cropped_img)

    return cropped_img_list


def rescale_img_list(img_list: Iterable[np.ndarray], scale: float) -> list[np.ndarray]:
    rescaled_img_list = []

    for img in img_list:
        rescaled_img = rescale(img, scale)
        rescaled_img_list.append(rescaled_img)

    return rescaled_img_list


def show_image(img: np.ndarray, max_value: int = 255) -> None:
    img = np.array(img)
    img = img * max_value / img.max()
    Image.fromarray(img).show()

    return
