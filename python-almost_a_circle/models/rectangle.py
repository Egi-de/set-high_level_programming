#!/usr/bin/python3
"""Defines the Rectangle class."""
from models.base import Base


class Rectangle(Base):
    """A rectangle with a width, a height and an x/y position."""

    def __init__(self, width, height, x=0, y=0, id=None):
        """Initialize a new Rectangle.

        Args:
            width (int): the width of the new Rectangle.
            height (int): the height of the new Rectangle.
            x (int): the x position of the new Rectangle.
            y (int): the y position of the new Rectangle.
            id (int): the id of the new Rectangle.

        Raises:
            TypeError: if width, height, x or y is not an integer.
            ValueError: if width or height <= 0, or if x or y < 0.
        """
        super().__init__(id)
        self.width = width
        self.height = height
        self.x = x
        self.y = y

    @staticmethod
    def validate_integer(name, value, positive=True):
        """Check that value is an integer within the allowed range.

        Args:
            name (str): the attribute name used in the error message.
            value (int): the value to check.
            positive (bool): True if value must be > 0,
                False if value must be >= 0.
        """
        if type(value) is not int:
            raise TypeError("{} must be an integer".format(name))
        if positive and value <= 0:
            raise ValueError("{} must be > 0".format(name))
        if not positive and value < 0:
            raise ValueError("{} must be >= 0".format(name))

    @property
    def width(self):
        """Get or set the width of the Rectangle."""
        return self.__width

    @width.setter
    def width(self, value):
        """Set the width after validating it."""
        self.validate_integer("width", value)
        self.__width = value

    @property
    def height(self):
        """Get or set the height of the Rectangle."""
        return self.__height

    @height.setter
    def height(self, value):
        """Set the height after validating it."""
        self.validate_integer("height", value)
        self.__height = value

    @property
    def x(self):
        """Get or set the x position of the Rectangle."""
        return self.__x

    @x.setter
    def x(self, value):
        """Set the x after validating it."""
        self.validate_integer("x", value, False)
        self.__x = value

    @property
    def y(self):
        """Get or set the y position of the Rectangle."""
        return self.__y

    @y.setter
    def y(self, value):
        """Set the y after validating it."""
        self.validate_integer("y", value, False)
        self.__y = value

    def area(self):
        """Return the area of the Rectangle."""
        return self.width * self.height

    def display(self):
        """Print the Rectangle with the # character, using x and y."""
        print("\n" * self.y, end="")
        for _ in range(self.height):
            print(" " * self.x + "#" * self.width)

    def update(self, *args, **kwargs):
        """Update the attributes of the Rectangle.

        Args:
            *args (ints): new values in this order: id, width, height, x, y.
            **kwargs (dict): new key/value pairs of attributes.
                Skipped when *args is not empty.
        """
        attrs = ("id", "width", "height", "x", "y")
        if args:
            for attr, value in zip(attrs, args):
                setattr(self, attr, value)
        else:
            for key, value in kwargs.items():
                if key in attrs:
                    setattr(self, key, value)

    def to_dictionary(self):
        """Return the dictionary representation of the Rectangle."""
        return {
            "id": self.id,
            "width": self.width,
            "height": self.height,
            "x": self.x,
            "y": self.y
        }

    def __str__(self):
        """Return the print() and str() representation of the Rectangle."""
        return "[Rectangle] ({}) {}/{} - {}/{}".format(
            self.id, self.x, self.y, self.width, self.height)
