# Python - Almost a circle

This project puts together everything from the earlier Python projects:
classes, inheritance, properties, `*args`/`**kwargs`, exceptions, JSON and
CSV serialization, file I/O, unit tests and Turtle graphics.

There are three classes, each one built on the one before it:

| Class | File | Description |
|-------|------|-------------|
| `Base` | `models/base.py` | Manages the `id` of every instance and handles JSON/CSV saving, loading and drawing |
| `Rectangle` | `models/rectangle.py` | Inherits from `Base`. Validated `width`, `height`, `x`, `y`, plus `area()`, `display()`, `update()`, `to_dictionary()` |
| `Square` | `models/square.py` | Inherits from `Rectangle`. Adds `size`, with its own `update()`, `to_dictionary()` and `__str__` |

## Tasks

| # | Task | File |
|---|------|------|
| 0 | If it's not tested it doesn't work | `tests/` |
| 1 | Base class | `models/base.py`, `models/__init__.py` |
| 2 | First Rectangle | `models/rectangle.py` |
| 3 | Validate attributes | `models/rectangle.py` |
| 4 | Area first | `models/rectangle.py` |
| 5 | Display #0 | `models/rectangle.py` |
| 6 | `__str__` | `models/rectangle.py` |
| 7 | Display #1 | `models/rectangle.py` |
| 8 | Update #0 | `models/rectangle.py` |
| 9 | Update #1 | `models/rectangle.py` |
| 10 | And now, the Square! | `models/square.py` |
| 11 | Square size | `models/square.py` |
| 12 | Square update | `models/square.py` |
| 13 | Rectangle instance to dictionary | `models/rectangle.py` |
| 14 | Square instance to dictionary | `models/square.py` |
| 15 | Dictionary to JSON string | `models/base.py` |
| 16 | JSON string to file | `models/base.py` |
| 17 | JSON string to dictionary | `models/base.py` |
| 18 | Dictionary to instance | `models/base.py` |
| 19 | File to instances | `models/base.py` |
| 20 | JSON ok, but CSV? | `models/base.py` |
| 21 | Let's draw it | `models/base.py` |

## Running the tests

    python3 -m unittest discover tests

## Drawing

`Base.draw(list_rectangles, list_squares)` opens a Turtle window and draws
every Rectangle (pink) and Square (green) at its own x/y position. Try it
with:

    ./101-main.py

Click the window to close it. Turtle needs Tk, so on Ubuntu you may first
need `sudo apt install python3-tk`.
