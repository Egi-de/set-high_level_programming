#!/usr/bin/python3
"""Unittest cases for models/rectangle.py."""
import io
import unittest
from unittest.mock import patch
from models.base import Base
from models.rectangle import Rectangle


class TestRectangleInstantiation(unittest.TestCase):
    """Tests for the Rectangle constructor and getters/setters."""

    def setUp(self):
        """Reset the instance counter before each test."""
        Base._Base__nb_objects = 0

    def test_is_base(self):
        """Test is base."""
        self.assertIsInstance(Rectangle(1, 2), Base)

    def test_ids(self):
        """Test ids."""
        r1 = Rectangle(10, 2)
        r2 = Rectangle(2, 10)
        r3 = Rectangle(10, 2, 0, 0, 12)
        self.assertEqual((r1.id, r2.id, r3.id), (1, 2, 12))

    def test_getters(self):
        """Test getters."""
        r = Rectangle(10, 2, 3, 4, 5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id),
                         (10, 2, 3, 4, 5))

    def test_default_x_y(self):
        """Test default x y."""
        r = Rectangle(10, 2)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_setters(self):
        """Test setters."""
        r = Rectangle(10, 2)
        r.width, r.height, r.x, r.y = 7, 8, 9, 0
        self.assertEqual((r.width, r.height, r.x, r.y), (7, 8, 9, 0))

    def test_private_attributes(self):
        """Test private attributes."""
        r = Rectangle(10, 2)
        for name in ("__width", "__height", "__x", "__y"):
            with self.assertRaises(AttributeError):
                getattr(r, name)

    def test_missing_args(self):
        """Test missing args."""
        with self.assertRaises(TypeError):
            Rectangle()
        with self.assertRaises(TypeError):
            Rectangle(1)

    def test_too_many_args(self):
        """Test too many args."""
        with self.assertRaises(TypeError):
            Rectangle(1, 2, 3, 4, 5, 6)


class TestRectangleValidation(unittest.TestCase):
    """Tests for the validation of width, height, x and y."""

    def check(self, exc, msg, *args):
        """Assert that Rectangle(*args) raises exc with message msg."""
        with self.assertRaises(exc) as ctx:
            Rectangle(*args)
        self.assertEqual(str(ctx.exception), msg)

    def test_width_type(self):
        """Test width type."""
        for bad in ("2", 2.5, None, [2], {"a": 1}, (2,), True):
            self.check(TypeError, "width must be an integer", bad, 2)

    def test_height_type(self):
        """Test height type."""
        for bad in ("2", 2.5, None, [2], {"a": 1}, (2,), True):
            self.check(TypeError, "height must be an integer", 2, bad)

    def test_x_type(self):
        """Test x type."""
        for bad in ("2", 2.5, None, [2], {}, (2,), True):
            self.check(TypeError, "x must be an integer", 2, 2, bad)

    def test_y_type(self):
        """Test y type."""
        for bad in ("2", 2.5, None, [2], {}, (2,), True):
            self.check(TypeError, "y must be an integer", 2, 2, 0, bad)

    def test_width_value(self):
        """Test width value."""
        self.check(ValueError, "width must be > 0", 0, 2)
        self.check(ValueError, "width must be > 0", -10, 2)

    def test_height_value(self):
        """Test height value."""
        self.check(ValueError, "height must be > 0", 2, 0)
        self.check(ValueError, "height must be > 0", 2, -1)

    def test_x_value(self):
        """Test x value."""
        self.check(ValueError, "x must be >= 0", 2, 2, -1)

    def test_y_value(self):
        """Test y value."""
        self.check(ValueError, "y must be >= 0", 10, 2, 3, -1)

    def test_zero_x_y_allowed(self):
        """Test zero x y allowed."""
        r = Rectangle(2, 2, 0, 0)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_order_of_checks(self):
        """Test order of checks."""
        self.check(TypeError, "width must be an integer", "1", "2")
        self.check(TypeError, "height must be an integer", 1, "2", -1)
        self.check(ValueError, "width must be > 0", -1, "2")
        self.check(TypeError, "x must be an integer", 1, 2, "3", -1)

    def test_setter_validation(self):
        """Test setter validation."""
        r = Rectangle(10, 2)
        with self.assertRaises(ValueError) as ctx:
            r.width = -10
        self.assertEqual(str(ctx.exception), "width must be > 0")
        with self.assertRaises(TypeError) as ctx:
            r.x = {}
        self.assertEqual(str(ctx.exception), "x must be an integer")


class TestRectangleMethods(unittest.TestCase):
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
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def test_area_after_update(self):
        """Test area after update."""
        r = Rectangle(2, 2)
        r.width = 5
        self.assertEqual(r.area(), 10)

    def test_display_simple(self):
        """Test display simple."""
        self.assertEqual(self.output(Rectangle(2, 2).display), "##\n##\n")

    def test_display_x_y(self):
        """Test display x y."""
        r = Rectangle(2, 3, 2, 2)
        self.assertEqual(self.output(r.display), "\n\n  ##\n  ##\n  ##\n")

    def test_display_x_only(self):
        """Test display x only."""
        r = Rectangle(3, 2, 1, 0)
        self.assertEqual(self.output(r.display), " ###\n ###\n")

    def test_str(self):
        """Test str."""
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)),
                         "[Rectangle] (1) 1/0 - 5/5")

    def test_update_args(self):
        """Test update args."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 10/10")
        r.update(89, 2)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")
        r.update(89, 2, 3)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/3")
        r.update(89, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 4/10 - 2/3")
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_too_many_args(self):
        """Test update too many args."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89, 2, 3, 4, 5, 6)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_kwargs(self):
        """Test update kwargs."""
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/1")
        r.update(width=1, x=2)
        self.assertEqual(str(r), "[Rectangle] (1) 2/10 - 1/1")
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")

    def test_update_args_skip_kwargs(self):
        """Test update args skip kwargs."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89, 2, height=7)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")

    def test_update_unknown_key(self):
        """Test update unknown key."""
        r = Rectangle(10, 10, 10, 10)
        r.update(color="red")
        self.assertFalse(hasattr(r, "color"))

    def test_update_validation(self):
        """Test update validation."""
        r = Rectangle(10, 10)
        with self.assertRaises(TypeError):
            r.update(89, "2")
        with self.assertRaises(ValueError):
            r.update(width=0)
        with self.assertRaises(ValueError):
            r.update(x=-1)

    def test_to_dictionary(self):
        """Test to dictionary."""
        r1 = Rectangle(10, 2, 1, 9)
        d = r1.to_dictionary()
        self.assertEqual(type(d), dict)
        self.assertEqual(d, {"id": 1, "width": 10, "height": 2,
                             "x": 1, "y": 9})
        r2 = Rectangle(1, 1)
        r2.update(**d)
        self.assertEqual(str(r2), str(r1))
        self.assertNotEqual(r1, r2)


if __name__ == "__main__":
    unittest.main()
