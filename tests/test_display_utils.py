"""Tests for display helpers."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from src.display_utils import display_all_parsed_puzzles, display_match


def test_display_all_parsed_puzzles(capsys):
    display_all_parsed_puzzles([[":ar:", ":ba:"], [":ch:"]])
    assert capsys.readouterr().out == ":ar: :ba:\n:ch:\n"


def test_display_match_draws_rectangle(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    image = np.zeros((4, 8))
    template = np.ones((4, 4))
    display_match(image, template, x=4, y=0)
    fig = plt.gcf()
    assert len(fig.axes) == 2
    assert len(fig.axes[0].patches) == 1
    plt.close(fig)
