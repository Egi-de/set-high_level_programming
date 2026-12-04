#!/usr/bin/python3
"""Defines the Student class."""


class Student:
    """A student with a first name, a last name and an age."""

    def __init__(self, first_name, last_name, age):
        """Initialize a new Student.

        Args:
            first_name (str): the first name of the student.
            last_name (str): the last name of the student.
            age (int): the age of the student.
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self, attrs=None):
        """Return the dictionary representation of the Student.

        Args:
            attrs (list): if it is a list of strings, only the attributes
                named in it are returned. Otherwise all are returned.
        """
        if (type(attrs) is list and
                all(type(name) is str for name in attrs)):
            return {name: getattr(self, name) for name in attrs
                    if hasattr(self, name)}
        return self.__dict__

    def reload_from_json(self, json):
        """Replace all attributes of the Student with those in json.

        Args:
            json (dict): attribute names mapped to their new values.
        """
        for key, value in json.items():
            setattr(self, key, value)
