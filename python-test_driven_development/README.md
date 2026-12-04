# Python - Test-driven development

This project is about writing tests before or alongside the code:
interactive tests with `doctest` (the `.txt` files in `tests/`) and unit
tests with the `unittest` module.

## Tasks

| # | Task | Files | Description |
|---|------|-------|-------------|
| 0 | Integers addition | `0-add_integer.py`, `tests/0-add_integer.txt` | Adds 2 integers, casting floats to integers first |
| 1 | Divide a matrix | `2-matrix_divided.py`, `tests/2-matrix_divided.txt` | Divides all elements of a matrix, rounded to 2 decimals |
| 2 | Say my name | `3-say_my_name.py`, `tests/3-say_my_name.txt` | Prints `My name is <first name> <last name>` |
| 3 | Print square | `4-print_square.py`, `tests/4-print_square.txt` | Prints a square with the `#` character |
| 4 | Text indentation | `5-text_indentation.py`, `tests/5-text_indentation.txt` | Prints 2 new lines after each `.`, `?` and `:` |
| 5 | Max integer - Unittest | `tests/6-max_integer_test.py` | Unit tests for `max_integer()` in `6-max_integer.py` |
| 6 | Matrix multiplication | `100-matrix_mul.py`, `tests/100-matrix_mul.txt` | Multiplies 2 matrices |
| 7 | Lazy matrix multiplication | `101-lazy_matrix_mul.py`, `tests/101-lazy_matrix_mul.txt` | Multiplies 2 matrices with NumPy |

## Running the tests

Interactive tests:

    python3 -m doctest -v ./tests/0-add_integer.txt

Unit tests:

    python3 -m unittest tests.6-max_integer_test
