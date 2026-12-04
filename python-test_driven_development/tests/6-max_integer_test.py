#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Test cases for the max_integer function."""

    def test_ordered_list(self):
        """Max at the end of the list."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        """Max in the middle of the list."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """Max at the start of the list."""
        self.assertEqual(max_integer([4, 3, 2, 1]), 4)

    def test_empty_list(self):
        """An empty list returns None."""
        self.assertIsNone(max_integer([]))

    def test_no_argument(self):
        """No argument uses the default empty list."""
        self.assertIsNone(max_integer())

    def test_one_element(self):
        """A list with one element returns that element."""
        self.assertEqual(max_integer([7]), 7)

    def test_negative_numbers(self):
        """Only negative numbers."""
        self.assertEqual(max_integer([-5, -2, -9]), -2)

    def test_mixed_signs(self):
        """Negative and positive numbers."""
        self.assertEqual(max_integer([-1, 0, 5, -10]), 5)

    def test_duplicates(self):
        """The max appears more than once."""
        self.assertEqual(max_integer([3, 7, 7, 1]), 7)

    def test_all_equal(self):
        """All elements are the same."""
        self.assertEqual(max_integer([2, 2, 2]), 2)

    def test_floats(self):
        """A list of floats."""
        self.assertEqual(max_integer([1.5, 2.25, 0.5]), 2.25)

    def test_ints_and_floats(self):
        """A list mixing integers and floats."""
        self.assertEqual(max_integer([1, 2.5, 2]), 2.5)

    def test_large_numbers(self):
        """Very large integers."""
        self.assertEqual(max_integer([10 ** 20, 10 ** 21, 5]), 10 ** 21)

    def test_string(self):
        """A string returns its highest character."""
        self.assertEqual(max_integer("School"), "o")

    def test_empty_string(self):
        """An empty string returns None."""
        self.assertIsNone(max_integer(""))

    def test_list_of_strings(self):
        """A list of strings returns the highest one."""
        self.assertEqual(max_integer(["a", "abc", "b"]), "b")

    def test_tuple(self):
        """A tuple works like a list."""
        self.assertEqual(max_integer((1, 9, 3)), 9)

    def test_none(self):
        """None raises a TypeError."""
        with self.assertRaises(TypeError):
            max_integer(None)

    def test_mixed_types(self):
        """Comparing numbers and strings raises a TypeError."""
        with self.assertRaises(TypeError):
            max_integer([1, "2", 3])


if __name__ == "__main__":
    unittest.main()
