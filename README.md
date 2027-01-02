# Python Mini Projects

Small command-line games written in plain Python 3 — no third-party
dependencies, just the standard library.

## Projects

- `dicesimulator.py` — dice roller: press Enter to roll a six-sided
  die, or type `q` to quit.
- `tictactoe.py` — two-player Tic Tac Toe on a 3x3 board; players
  take turns entering a row and column (0, 1 or 2).

## How to run

```bash
git clone https://github.com/Pirate9678/projects.git
cd projects
python3 dicesimulator.py   # or: python3 tictactoe.py
```

Both games run entirely in the terminal and prompt for input as they
go.

## Example session

```text
$ python3 dicesimulator.py
Press Enter to roll the dice or type 'q' to quit:
You rolled: 4
Press Enter to roll the dice or type 'q' to quit: q
Thanks for playing! Goodbye
```

## Tests

```bash
pytest -q
```

The tests cover the dice roll range and tic-tac-toe win/draw
detection.

## Requirements

- Python 3 (any recent version); no packages to install.
- On Windows, use `python` instead of `python3` if `python3` is not
  recognised.
