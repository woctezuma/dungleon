"""Central configuration: magic numbers extracted from the pipeline.

Keeping these values in one place makes the image-processing pipeline
easier to tune (e.g. when the game changes its puzzle layout) and easier
to document.
"""

# --- Puzzle layout (see src/puzzle_utils.py) ---
# Width of one puzzle element (sprite) inside a solution screenshot, in pixels.
ELEMENT_WIDTH: int = 128
# Horizontal gap between two consecutive puzzle elements, in pixels.
ELEMENT_OFFSET: int = 15

# --- Sprite calibration (see src/sprite_utils.py) ---
# Width of a trimmed "knight" sprite as it appears in a puzzle screenshot.
TRIMMED_KNIGHT_PUZZLE_WIDTH: int = 86
# Width of the same trimmed "knight" sprite in the aggregated characters.png.
TRIMMED_KNIGHT_SPRITE_WIDTH: int = 52

# --- Template matching (see src/match_utils.py) ---
# Otsu threshold factor used to strip the frame from a binary sprite
# when the sprite is larger than the template.
OTSU_FACTOR: float = 0.87

# --- Download safety cap (see src/download_utils.py) ---
# Refuse to download more than this many solution images in one run.
MAX_DOWNLOADS: int = 1000
