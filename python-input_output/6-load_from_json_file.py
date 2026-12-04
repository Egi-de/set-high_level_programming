#!/usr/bin/python3
"""Defines a function that creates an object from a JSON file."""
import json


def load_from_json_file(filename):
    """Return the Python object stored as JSON in filename.

    Args:
        filename (str): the name of the JSON file to read.
    """
    with open(filename, encoding="utf-8") as f:
        return json.load(f)
