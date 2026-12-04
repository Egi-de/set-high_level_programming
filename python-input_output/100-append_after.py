#!/usr/bin/python3
"""Defines a function that inserts text after matching lines."""


def append_after(filename="", search_string="", new_string=""):
    """Insert new_string after each line of filename that has search_string.

    Args:
        filename (str): the name of the file to update.
        search_string (str): the text to look for in each line.
        new_string (str): the text to insert after a matching line.
    """
    text = ""
    with open(filename, encoding="utf-8") as f:
        for line in f:
            text += line
            if search_string in line:
                text += new_string
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
