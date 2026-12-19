"""Loaders for text files and images."""

from typing import Any


def load_txt(fname: str, verbose: bool = True) -> list[str]:
    """Read a text file into a list of stripped lines."""
    with open(fname, "r", encoding="utf8") as f:
        lines = f.readlines()

    data = [row.strip() for row in lines]

    if verbose:
        print(data)

    return data


def load_img(fname: str, as_gray: bool = True) -> Any:
    """Read an image with scikit-image (imported lazily so text-only
    utilities work without the heavy image dependency installed)."""
    import skimage.io

    return skimage.io.imread(fname, as_gray=as_gray)
