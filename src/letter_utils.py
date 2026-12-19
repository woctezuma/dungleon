"""Encode/decode solutions as strings of letters.

`data/letters.txt` holds 20 letters in a *specific* (non-alphabetical) order:
    A B C E D F G K M N O S I H T R V W X Z
`data/characters.md` holds the 20 character shortcodes in alphabetical order:
    :ar: :ba: :ch: :co: :dr: :fr: :go: :ki: :ma: :ne:
    :or: :sk: :sp: :th: :tr: :ty: :vi: :wa: :wi: :zo:

The i-th letter is the code for the i-th character, e.g. `:co:` -> `E` and
`:dr:` -> `D`.  This gives a compact, text-friendly representation of every
solution, e.g. `:ar: :ch: :ba: :ba: :wi:` -> `ACBBW`.
"""

from src.data_utils import get_fname_for_character_markdown, get_fname_for_letters
from src.load_utils import load_txt


def load_letter_to_char() -> dict[str, str]:
    """Return the mapping letter -> character shortcode, e.g. {'A': ':ar:', ...}."""
    letters = load_txt(get_fname_for_letters(), verbose=False)
    chars = load_txt(get_fname_for_character_markdown(), verbose=False)
    assert len(letters) == len(chars), (
        f"letters.txt has {len(letters)} entries but characters.md has {len(chars)}"
    )
    return dict(zip(letters, chars))


def load_char_to_letter() -> dict[str, str]:
    """Return the inverse mapping character shortcode -> letter, e.g. {':ar:': 'A', ...}."""
    return {char: letter for letter, char in load_letter_to_char().items()}


def encode_solution(solution: list[str]) -> str:
    """Encode a solution (list of 5 shortcodes) as a letter string."""
    char_to_letter = load_char_to_letter()
    return "".join(char_to_letter[char] for char in solution)


def decode_solution(code: str) -> list[str]:
    """Decode a letter string back into a list of character shortcodes."""
    letter_to_char = load_letter_to_char()
    return [letter_to_char[letter] for letter in code]


def encode_all_solutions(solutions: list[list[str]]) -> list[str]:
    """Encode a list of solutions into letter strings."""
    return [encode_solution(solution) for solution in solutions]
