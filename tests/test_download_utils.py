"""Tests for download helpers (network access is mocked)."""

import pytest

from src import download_utils


def test_get_file_ext():
    assert download_utils.get_file_ext("https://example.com/a.jpg") == "jpg"
    assert download_utils.get_file_ext("https://example.com/archive.tar.gz") == "gz"


def test_download_files_refuses_too_many(monkeypatch, tmp_path):
    monkeypatch.setattr(download_utils, "MAX_DOWNLOADS", 2)
    with pytest.raises(AssertionError):
        download_utils.download_files(["u1", "u2", "u3"], output_folder=str(tmp_path) + "/")


def test_download_files_names_and_skip_existing(monkeypatch, tmp_path):
    downloaded = []

    def fake_download(url, fname):
        downloaded.append((url, fname))
        return fname

    monkeypatch.setattr(download_utils, "download_file", fake_download)
    folder = str(tmp_path) + "/"
    (tmp_path / "001.jpg").touch()

    download_utils.download_files(
        ["https://example.com/1.jpg", "https://example.com/2.png"],
        output_folder=folder,
    )

    # 001.jpg already exists: skipped; only the second file is downloaded.
    assert downloaded == [("https://example.com/2.png", folder + "002.png")]
