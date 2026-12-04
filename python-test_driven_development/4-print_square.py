#!/usr/bin/python3
"""Square printing module.

This module supplies one function, print_square(), that prints a
square made of the # character.
"""


def print_square(size):
    """Print a square of # characters with sides of length size.

    Raises:
        TypeError: if size is not an integer.
        ValueError: if size is less than 0.
    """
    if not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")
    for _ in range(size):
        print("#" * size)
