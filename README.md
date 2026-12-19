# Dungleon

This repository contains Python code to study the hidden rules of Dungleon.

[![Dungleon][img-cover]][game]
[![CI][img-ci]][ci]

## Characters

[![Sprites][img-sprites]][img-sprites-original]

As official emojis:
:bow_and_arrow: :bat: :moneybag: :yellow_circle: :dragon_face: :frog: :japanese_goblin: :crown: 🧙‍♀️ :imp: :japanese_ogre: :skull: :spider: :bust_in_silhouette: 🤡 :trophy: :man_farmer: :person_fencing: 🧙‍♂️ :zombie:

## Requirements

- Install the latest version of [Python 3.X][python-download].
- Install the required packages:

```bash
pip install -r requirements.txt
```

The demo scripts display images with `mediapy`. An interactive Qt backend is
optional and can be installed separately with `pip install PyQt5`.

## Usage

### Analyze patterns in solutions

To analyze patterns in solutions (character frequencies, positional
statistics, common pairs, and letter-encoded solutions), run:

```bash
python analyze_solutions.py          # uses data/solutions.seen.md
python analyze_solutions.py --all    # uses data/solutions.md
```

Solutions can be encoded as short letter strings via the mapping in
[`data/letters.txt`][letters] (i-th letter <-> i-th character), e.g.
`:ar: :ch: :ba: :ba: :wi:` -> `ACBBX`. See [`src/letter_utils.py`](src/letter_utils.py).

To analyze patterns in solutions interactively, run [`dungleon.ipynb`][colab-notebook]
[![Open In Colab][colab-badge]][colab-notebook]

### Suggest starter guesses

To rank candidate starter guesses by expected information gain over the
archived solutions, run:

```bash
python suggest_starter_guesses.py          # uses data/solutions.seen.md
python suggest_starter_guesses.py --all    # uses data/solutions.md
python suggest_starter_guesses.py --top 20 # show more guesses
```

The information gain of a guess is the entropy (in bits) of the feedback it
produces over the archive: the more evenly a guess splits the archived
solutions into distinct feedback groups, the more is learned from it. See
[`src/guess_utils.py`](src/guess_utils.py) for the scoring details.

### Match image templates with solutions

1) To download puzzles solutions for previous days, run:

```bash
python download_puzzle_solutions.py 
```

2) To parse puzzles solutions with template matching, run:

```bash
python parse_puzzle_solutions.py
```

After this step, you should have generated a file identical to [`data/solutions.md`][solutions-markdown].

![Template matching][template-matching]

### Run tests and type checks

```bash
pip install -r requirements-dev.txt
python -m pytest tests/
mypy
```

Both are run automatically by the [CI workflow][ci] on every push and pull
request.

## References

- The [official website][game]
- An [archive of solutions][solutions]
- [Rules][wiki-rules] found by the community of players
- A study of [the best starter guesses][dungleon-starter-guesses]

[ci]: <https://github.com/woctezuma/dungleon/actions/workflows/ci.yml>
[img-ci]: <https://github.com/woctezuma/dungleon/actions/workflows/ci.yml/badge.svg>
[python-download]: <https://www.python.org/downloads/>
[game]: <https://www.dungleon.com/>
[solutions]: <https://public.amplenote.com/v9pKb8k54NRetqnjUodLsFKF>
[img-cover]: <https://github.com/woctezuma/dungleon/wiki/img/cover.png>
[img-sprites]: <https://github.com/woctezuma/dungleon/wiki/img/sprites/big.png>
[img-sprites-original]: <https://www.dungleon.com/images/elements/big/sprites.png>
[template-matching]: <https://github.com/woctezuma/dungleon/wiki/img/template_matching.png>
[solutions-markdown]: <data/solutions.md>
[letters]: <data/letters.txt>
[wiki-rules]: <https://github.com/woctezuma/dungleon/wiki/Rules>
[dungleon-starter-guesses]: <https://github.com/woctezuma/dungleon-bot>
[colab-notebook]: <https://colab.research.google.com/github/woctezuma/dungleon/blob/colab/notebook/dungleon.ipynb>
[colab-badge]: <https://colab.research.google.com/assets/colab-badge.svg>
