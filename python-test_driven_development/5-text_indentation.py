#!/usr/bin/python3
"""Text indentation module.

This module supplies one function, text_indentation(), that prints a
text with 2 new lines after each '.', '?' and ':' character.
"""


def text_indentation(text):
    """Print text with 2 new lines after each '.', '?' and ':'.

    No printed line starts or ends with a space.

    Raises:
        TypeError: if text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    for char in ".?:":
        text = text.replace(char, char + "\n\n")
    lines = [line.strip(" ") for line in text.split("\n")]
    print("\n".join(lines), end="")
