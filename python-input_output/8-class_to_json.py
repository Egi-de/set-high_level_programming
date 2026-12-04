#!/usr/bin/python3
"""Defines a function that returns the dictionary of an object."""


def class_to_json(obj):
    """Return the dictionary description of obj for JSON serialization.

    Args:
        obj: an instance of a class whose attributes are all simple
            data structures (list, dict, str, int, bool).
    """
    return obj.__dict__
