#!/usr/bin/python3
"""Unittest cases for models/square.py."""
import io
import unittest
from unittest.mock import patch
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestSquareInstantiation(unittest.TestCase):
    """Tests for the Square constructor and the size property."""

    def setUp(self):
        """Reset the instance counter before each test."""
        Base._Base__nb_objects = 0

    def test_is_rectangle(self):
        """Test is rectangle."""
        self.assertIsInstance(Square(5), Rectangle)
        self.assertIsInstance(Square(5), Base)

    def test_ids(self):
        """Test ids."""
        s1 = Square(5)
        s2 = Square(2, 2)
        s3 = Square(3, 1, 3, 12)
        self.assertEqual((s1.id, s2.id, s3.id), (1, 2, 12))

    def test_attributes(self):
        """Test attributes."""
        s = Square(5, 1, 2, 3)
        self.assertEqual((s.size, s.width, s.height, s.x, s.y, s.id),
                         (5, 5, 5, 1, 2, 3))

    def test_size_setter(self):
        """Test size setter."""
        s = Square(5)
        s.size = 10
        self.assertEqual((s.size, s.width, s.height), (10, 10, 10))

    def test_no_new_attributes(self):
        """Test no new attributes."""
        s = Square(5)
        self.assertNotIn("_Square__size", s.__dict__)
        self.assertNotIn("size", s.__dict__)

    def test_missing_args(self):
        """Test missing args."""
        with self.assertRaises(TypeError):
            Square()

    def test_too_many_args(self):
        """Test too many args."""
        with self.assertRaises(TypeError):
            Square(1, 2, 3, 4, 5)


class TestSquareValidation(unittest.TestCase):
    """Validation is inherited from Rectangle (width messages)."""

    def test_size_type(self):
        """Test size type."""
        for bad in ("9", 2.5, None, [2], True):
            with self.assertRaises(TypeError) as ctx:
                Square(bad)
            self.assertEqual(str(ctx.exception), "width must be an integer")

    def test_size_value(self):
        """Test size value."""
        for bad in (0, -3):
            with self.assertRaises(ValueError) as ctx:
                Square(bad)
            self.assertEqual(str(ctx.exception), "width must be > 0")

    def test_size_setter_errors(self):
        """Test size setter errors."""
        s = Square(5)
        with self.assertRaises(TypeError) as ctx:
            s.size = "9"
        self.assertEqual(str(ctx.exception), "width must be an integer")
        with self.assertRaises(ValueError) as ctx:
            s.size = 0
        self.assertEqual(str(ctx.exception), "width must be > 0")

    def test_x_y(self):
        """Test x y."""
        with self.assertRaises(TypeError) as ctx:
            Square(2, "1")
        self.assertEqual(str(ctx.exception), "x must be an integer")
        with self.assertRaises(ValueError) as ctx:
            Square(2, 1, -1)
        self.assertEqual(str(ctx.exception), "y must be >= 0")


class TestSquareMethods(unittest.TestCase):
    """Tests for area, display, __str__, update and to_dictionary."""

    def setUp(self):
        """Reset the instance counter before each test."""
        Base._Base__nb_objects = 0

    def output(self, func):
        """Return what func() prints to stdout."""
        with patch("sys.stdout", new=io.StringIO()) as out:
            func()
        return out.getvalue()

    def test_area(self):
        """Test area."""
        self.assertEqual(Square(5).area(), 25)
        self.assertEqual(Square(2, 2).area(), 4)

    def test_display(self):
        """Test display."""
        self.assertEqual(self.output(Square(2, 2).display), "  ##\n  ##\n")
        self.assertEqual(self.output(Square(3, 1, 3).display),
                         "\n\n\n ###\n ###\n ###\n")

    def test_str(self):
        """Test str."""
        self.assertEqual(str(Square(5)), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(Square(3, 1, 3)), "[Square] (2) 1/3 - 3")

    def test_update_args(self):
        """Test update args."""
        s = Square(5)
        s.update(10)
        self.assertEqual(str(s), "[Square] (10) 0/0 - 5")
        s.update(1, 2)
        self.assertEqual(str(s), "[Square] (1) 0/0 - 2")
        s.update(1, 2, 3)
        self.assertEqual(str(s), "[Square] (1) 3/0 - 2")
        s.update(1, 2, 3, 4)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_kwargs(self):
        """Test update kwargs."""
        s = Square(5, 3, 4)
        s.update(x=12)
        self.assertEqual(str(s), "[Square] (1) 12/4 - 5")
        s.update(size=7, y=1)
        self.assertEqual(str(s), "[Square] (1) 12/1 - 7")
        s.update(size=7, id=89, y=1)
        self.assertEqual(str(s), "[Square] (89) 12/1 - 7")

    def test_update_args_skip_kwargs(self):
        """Test update args skip kwargs."""
        s = Square(5)
        s.update(3, size=9)
        self.assertEqual(str(s), "[Square] (3) 0/0 - 5")

    def test_update_validation(self):
        """Test update validation."""
        s = Square(5)
        with self.assertRaises(TypeError):
            s.update(1, "2")
        with self.assertRaises(ValueError):
            s.update(size=-2)

    def test_to_dictionary(self):
        """Test to dictionary."""
        s1 = Square(10, 2, 1)
        d = s1.to_dictionary()
        self.assertEqual(type(d), dict)
        self.assertEqual(d, {"id": 1, "size": 10, "x": 2, "y": 1})
        s2 = Square(1, 1)
        s2.update(**d)
        self.assertEqual(str(s2), str(s1))
        self.assertNotEqual(s1, s2)

    def test_create_and_load(self):
        """Test create and load."""
        s = Square.create(**{"id": 89, "size": 4, "x": 1})
        self.assertEqual(str(s), "[Square] (89) 1/0 - 4")


if __name__ == "__main__":
    unittest.main()
