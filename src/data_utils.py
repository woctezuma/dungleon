"""Paths to the files stored under `data/`."""

from pathlib import Path

DATA_FOLDER = "data/"


def get_data_folder() -> str:
    """Return the data folder, creating it if needed."""
    Path(DATA_FOLDER).mkdir(exist_ok=True)
    return DATA_FOLDER


def get_solution_image_folder() -> str:
    """Return the folder holding downloaded solution screenshots."""
    folder_name = get_data_folder() + "solutions/"
    Path(folder_name).mkdir(exist_ok=True)
    return folder_name


def get_puzzle_name_pattern() -> str:
    """Return the glob pattern matching downloaded puzzle screenshots."""
    puzzle_folder = get_solution_image_folder()
    file_ext = "jpg"
    return f"{puzzle_folder}*.{file_ext}"


def get_fname_for_character_sprites() -> str:
    return get_data_folder() + "characters.png"


def get_fname_for_character_markdown() -> str:
    return get_data_folder() + "characters.md"


def get_fname_for_character_names() -> str:
    return get_data_folder() + "characters.txt"


def get_fname_for_character_emojis() -> str:
    return get_data_folder() + "emojis.txt"


def get_fname_for_letters() -> str:
    return get_data_folder() + "letters.txt"


def get_fname_for_solution_markdown() -> str:
    return get_data_folder() + "solutions.md"


def get_fname_for_seen_solution_markdown() -> str:
    return get_data_folder() + "solutions.seen.md"


def get_fname_for_solution_urls() -> str:
    return get_data_folder() + "solutions.txt"
