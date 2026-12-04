#!/usr/bin/python3
"""Unittest cases for models/base.py."""
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


def remove_files():
    """Remove every file the save methods can create."""
    for name in ("Base", "Rectangle", "Square"):
        for ext in (".json", ".csv"):
            try:
                os.remove(name + ext)
            except IOError:
                pass


class TestBaseInstantiation(unittest.TestCase):
    """Tests for the Base constructor and the id counter."""

    def setUp(self):
        """Reset the instance counter before each test."""
        Base._Base__nb_objects = 0

    def test_no_id(self):
        """Test no id."""
        self.assertEqual(Base().id, 1)

    def test_consecutive_ids(self):
        """Test consecutive ids."""
        b1 = Base()
        b2 = Base()
        b3 = Base()
        self.assertEqual((b1.id, b2.id, b3.id), (1, 2, 3))

    def test_given_id(self):
        """Test given id."""
        self.assertEqual(Base(12).id, 12)

    def test_given_id_does_not_increment(self):
        """Test given id does not increment."""
        b1 = Base()
        b2 = Base(12)
        b3 = Base()
        self.assertEqual((b1.id, b2.id, b3.id), (1, 12, 2))

    def test_none_id(self):
        """Test none id."""
        b1 = Base(None)
        b2 = Base(None)
        self.assertEqual(b2.id, b1.id + 1)

    def test_zero_and_negative_id(self):
        """Test zero and negative id."""
        self.assertEqual(Base(0).id, 0)
        self.assertEqual(Base(-5).id, -5)

    def test_other_id_types(self):
        """Test other id types."""
        self.assertEqual(Base("hello").id, "hello")
        self.assertEqual(Base([1, 2]).id, [1, 2])
        self.assertEqual(Base(5.5).id, 5.5)

    def test_id_is_public(self):
        """Test id is public."""
        b = Base(12)
        b.id = 15
        self.assertEqual(b.id, 15)

    def test_nb_objects_is_private(self):
        """Test nb objects is private."""
        with self.assertRaises(AttributeError):
            print(Base(12).__nb_objects)

    def test_too_many_args(self):
        """Test too many args."""
        with self.assertRaises(TypeError):
            Base(1, 2)


class TestToJsonString(unittest.TestCase):
    """Tests for the to_json_string static method."""

    def test_none(self):
        """Test none."""
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_empty_list(self):
        """Test empty list."""
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_one_dict(self):
        """Test one dict."""
        d = {"id": 1, "width": 10, "height": 7, "x": 2, "y": 8}
        result = Base.to_json_string([d])
        self.assertEqual(type(result), str)
        self.assertEqual(Base.from_json_string(result), [d])

    def test_two_dicts(self):
        """Test two dicts."""
        d1 = Rectangle(10, 7, 2, 8, 1).to_dictionary()
        d2 = Square(5, 1, 1, 2).to_dictionary()
        result = Base.to_json_string([d1, d2])
        self.assertEqual(Base.from_json_string(result), [d1, d2])

    def test_exact_string(self):
        """Test exact string."""
        self.assertEqual(Base.to_json_string([{"id": 1}]), '[{"id": 1}]')

    def test_no_args(self):
        """Test no args."""
        with self.assertRaises(TypeError):
            Base.to_json_string()


class TestFromJsonString(unittest.TestCase):
    """Tests for the from_json_string static method."""

    def test_none(self):
        """Test none."""
        self.assertEqual(Base.from_json_string(None), [])

    def test_empty_string(self):
        """Test empty string."""
        self.assertEqual(Base.from_json_string(""), [])

    def test_empty_list_string(self):
        """Test empty list string."""
        self.assertEqual(Base.from_json_string("[]"), [])

    def test_valid(self):
        """Test valid."""
        s = '[{"id": 89, "width": 10, "height": 4}]'
        result = Base.from_json_string(s)
        self.assertEqual(type(result), list)
        self.assertEqual(result, [{"id": 89, "width": 10, "height": 4}])

    def test_round_trip(self):
        """Test round trip."""
        data = [{"id": 89, "width": 10}, {"id": 7, "width": 1}]
        result = Base.from_json_string(Base.to_json_string(data))
        self.assertEqual(result, data)

    def test_no_args(self):
        """Test no args."""
        with self.assertRaises(TypeError):
            Base.from_json_string()


class TestSaveToFile(unittest.TestCase):
    """Tests for the save_to_file class method."""

    def setUp(self):
        """Reset the instance counter before each test."""
        Base._Base__nb_objects = 0

    def tearDown(self):
        """Delete files created by the tests."""
        remove_files()

    def read(self, filename):
        """Return the content of filename."""
        with open(filename, "r") as f:
            return f.read()

    def test_none(self):
        """Test none."""
        Rectangle.save_to_file(None)
        self.assertEqual(self.read("Rectangle.json"), "[]")

    def test_empty_list(self):
        """Test empty list."""
        Square.save_to_file([])
        self.assertEqual(self.read("Square.json"), "[]")

    def test_rectangles(self):
        """Test rectangles."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        content = Base.from_json_string(self.read("Rectangle.json"))
        self.assertEqual(content, [r1.to_dictionary(), r2.to_dictionary()])

    def test_squares(self):
        """Test squares."""
        s1 = Square(10, 7, 2, 8)
        Square.save_to_file([s1])
        content = Base.from_json_string(self.read("Square.json"))
        self.assertEqual(content, [s1.to_dictionary()])

    def test_overwrite(self):
        """Test overwrite."""
        Rectangle.save_to_file([Rectangle(10, 7), Rectangle(2, 4)])
        Rectangle.save_to_file([Rectangle(1, 1, 0, 0, 5)])
        content = Base.from_json_string(self.read("Rectangle.json"))
        self.assertEqual(len(content), 1)
        self.assertEqual(content[0]["id"], 5)

    def test_no_args(self):
        """Test no args."""
        with self.assertRaises(TypeError):
            Rectangle.save_to_file()


class TestCreate(unittest.TestCase):
    """Tests for the create class method."""

    def setUp(self):
        """Reset the instance counter before each test."""
        Base._Base__nb_objects = 0

    def test_rectangle(self):
        """Test rectangle."""
        r1 = Rectangle(3, 5, 1, 2, 7)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertEqual(str(r2), "[Rectangle] (7) 1/2 - 3/5")
        self.assertIsNot(r1, r2)
        self.assertNotEqual(r1, r2)

    def test_square(self):
        """Test square."""
        s1 = Square(3, 1, 2, 7)
        s2 = Square.create(**s1.to_dictionary())
        self.assertEqual(str(s2), "[Square] (7) 1/2 - 3")
        self.assertIsNot(s1, s2)

    def test_partial_dict(self):
        """Test partial dict."""
        r = Rectangle.create(**{"id": 89, "width": 4})
        self.assertEqual(str(r), "[Rectangle] (89) 0/0 - 4/1")

    def test_types(self):
        """Test types."""
        self.assertIsInstance(Rectangle.create(id=1), Rectangle)
        self.assertIsInstance(Square.create(id=1), Square)


class TestLoadFromFile(unittest.TestCase):
    """Tests for the load_from_file class method."""

    def setUp(self):
        """Reset the instance counter and remove old files."""
        Base._Base__nb_objects = 0
        remove_files()

    def tearDown(self):
        """Delete files created by the tests."""
        remove_files()

    def test_no_file(self):
        """Test no file."""
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_rectangles(self):
        """Test rectangles."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        output = Rectangle.load_from_file()
        self.assertEqual([str(r) for r in output], [str(r1), str(r2)])
        self.assertTrue(all(type(r) is Rectangle for r in output))

    def test_squares(self):
        """Test squares."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file([s1, s2])
        output = Square.load_from_file()
        self.assertEqual([str(s) for s in output], [str(s1), str(s2)])
        self.assertTrue(all(type(s) is Square for s in output))

    def test_saved_none(self):
        """Test saved none."""
        Rectangle.save_to_file(None)
        self.assertEqual(Rectangle.load_from_file(), [])


class TestCsv(unittest.TestCase):
    """Tests for save_to_file_csv and load_from_file_csv."""

    def setUp(self):
        """Reset the instance counter and remove old files."""
        Base._Base__nb_objects = 0
        remove_files()

    def tearDown(self):
        """Delete files created by the tests."""
        remove_files()

    def test_rectangle_format(self):
        """Test rectangle format."""
        Rectangle.save_to_file_csv([Rectangle(10, 7, 2, 8, 1)])
        with open("Rectangle.csv", "r") as f:
            self.assertEqual(f.read(), "1,10,7,2,8\n")

    def test_square_format(self):
        """Test square format."""
        Square.save_to_file_csv([Square(7, 9, 1, 6)])
        with open("Square.csv", "r") as f:
            self.assertEqual(f.read(), "6,7,9,1\n")

    def test_rectangles_round_trip(self):
        """Test rectangles round trip."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file_csv([r1, r2])
        output = Rectangle.load_from_file_csv()
        self.assertEqual([str(r) for r in output], [str(r1), str(r2)])

    def test_squares_round_trip(self):
        """Test squares round trip."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file_csv([s1, s2])
        output = Square.load_from_file_csv()
        self.assertEqual([str(s) for s in output], [str(s1), str(s2)])

    def test_none_and_empty(self):
        """Test none and empty."""
        Rectangle.save_to_file_csv(None)
        self.assertEqual(Rectangle.load_from_file_csv(), [])
        Square.save_to_file_csv([])
        self.assertEqual(Square.load_from_file_csv(), [])

    def test_no_file(self):
        """Test no file."""
        self.assertEqual(Rectangle.load_from_file_csv(), [])


class TestDraw(unittest.TestCase):
    """The draw method opens a window, so only check it exists."""

    def test_draw_is_static(self):
        """Test draw is static."""
        self.assertTrue(callable(Base.draw))
        self.assertIsInstance(Base.__dict__["draw"], staticmethod)


if __name__ == "__main__":
    unittest.main()
