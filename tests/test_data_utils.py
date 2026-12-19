"""Tests for the data/ path helpers."""

from src import data_utils


def test_get_data_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    folder = data_utils.get_data_folder()
    assert folder == "data/"
    assert (tmp_path / "data").is_dir()


def test_get_solution_image_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    folder = data_utils.get_solution_image_folder()
    assert folder == "data/solutions/"
    assert (tmp_path / "data" / "solutions").is_dir()


def test_get_puzzle_name_pattern(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert data_utils.get_puzzle_name_pattern() == "data/solutions/*.jpg"


def test_fname_getters(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert data_utils.get_fname_for_character_sprites() == "data/characters.png"
    assert data_utils.get_fname_for_character_markdown() == "data/characters.md"
    assert data_utils.get_fname_for_character_names() == "data/characters.txt"
    assert data_utils.get_fname_for_character_emojis() == "data/emojis.txt"
    assert data_utils.get_fname_for_letters() == "data/letters.txt"
    assert data_utils.get_fname_for_solution_markdown() == "data/solutions.md"
    assert (
        data_utils.get_fname_for_seen_solution_markdown() == "data/solutions.seen.md"
    )
    assert data_utils.get_fname_for_solution_urls() == "data/solutions.txt"
