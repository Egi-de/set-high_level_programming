#!/usr/bin/python3
"""Integer addition module.

This module supplies one function, add_integer(), that adds two
numbers after casting them to integers.
"""


def add_integer(a, b=98):
    """Return the integer sum of a and b.

    Floats are cast to integers before the addition.

    Raises:
        TypeError: if a or b is neither an integer nor a float.
    """
    if type(a) not in (int, float):
        raise TypeError("a must be an integer")
    if type(b) not in (int, float):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
