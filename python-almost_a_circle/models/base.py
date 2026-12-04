#!/usr/bin/python3
"""Defines the Base class, the root of every model in this project."""
import csv
import json


class Base:
    """Base model that manages the id attribute of all other classes.

    Attributes:
        __nb_objects (int): number of instances created without an id.
    """

    __nb_objects = 0

    def __init__(self, id=None):
        """Initialize a new Base.

        Args:
            id (int): the id of the new Base. When None, a new id is
                generated from the __nb_objects counter.
        """
        if id is not None:
            self.id = id
        else:
            Base.__nb_objects += 1
            self.id = Base.__nb_objects

    @staticmethod
    def to_json_string(list_dictionaries):
        """Return the JSON string representation of list_dictionaries.

        Args:
            list_dictionaries (list): a list of dictionaries.
        """
        if list_dictionaries is None or len(list_dictionaries) == 0:
            return "[]"
        return json.dumps(list_dictionaries)

    @classmethod
    def save_to_file(cls, list_objs):
        """Write the JSON string representation of list_objs to a file.

        The file is named <Class name>.json and is overwritten if it
        already exists.

        Args:
            list_objs (list): a list of instances that inherit from Base.
        """
        filename = cls.__name__ + ".json"
        if list_objs is None:
            list_dicts = []
        else:
            list_dicts = [obj.to_dictionary() for obj in list_objs]
        with open(filename, "w", encoding="utf-8") as jsonfile:
            jsonfile.write(cls.to_json_string(list_dicts))

    @staticmethod
    def from_json_string(json_string):
        """Return the list represented by the JSON string json_string.

        Args:
            json_string (str): a JSON string of a list of dictionaries.
        """
        if json_string is None or len(json_string) == 0:
            return []
        return json.loads(json_string)

    @classmethod
    def create(cls, **dictionary):
        """Return an instance with all attributes already set.

        A dummy instance is created first, then update() applies the
        real values.

        Args:
            **dictionary: key/value pairs of the attributes to set.
        """
        if cls.__name__ == "Rectangle":
            dummy = cls(1, 1)
        elif cls.__name__ == "Square":
            dummy = cls(1)
        else:
            return None
        dummy.update(**dictionary)
        return dummy

    @classmethod
    def load_from_file(cls):
        """Return a list of instances loaded from <Class name>.json.

        Returns an empty list if the file does not exist.
        """
        filename = cls.__name__ + ".json"
        try:
            with open(filename, "r", encoding="utf-8") as jsonfile:
                list_dicts = cls.from_json_string(jsonfile.read())
        except IOError:
            return []
        return [cls.create(**d) for d in list_dicts]

    @classmethod
    def save_to_file_csv(cls, list_objs):
        """Write the CSV representation of list_objs to a file.

        Format of each line:
            Rectangle: <id>,<width>,<height>,<x>,<y>
            Square: <id>,<size>,<x>,<y>

        Args:
            list_objs (list): a list of instances that inherit from Base.
        """
        filename = cls.__name__ + ".csv"
        if cls.__name__ == "Rectangle":
            fields = ["id", "width", "height", "x", "y"]
        else:
            fields = ["id", "size", "x", "y"]
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            if list_objs is None or len(list_objs) == 0:
                csvfile.write("[]")
                return
            writer = csv.DictWriter(csvfile, fieldnames=fields,
                                    lineterminator="\n")
            for obj in list_objs:
                writer.writerow(obj.to_dictionary())

    @classmethod
    def load_from_file_csv(cls):
        """Return a list of instances loaded from <Class name>.csv.

        Returns an empty list if the file does not exist.
        """
        filename = cls.__name__ + ".csv"
        if cls.__name__ == "Rectangle":
            fields = ["id", "width", "height", "x", "y"]
        else:
            fields = ["id", "size", "x", "y"]
        try:
            with open(filename, "r", newline="", encoding="utf-8") as csvfile:
                rows = [row for row in csv.reader(csvfile)
                        if row and row != ["[]"]]
        except IOError:
            return []
        list_dicts = [dict(zip(fields, map(int, row))) for row in rows]
        return [cls.create(**d) for d in list_dicts]

    @staticmethod
    def draw(list_rectangles, list_squares):
        """Open a window and draw all the Rectangles and Squares.

        Rectangles are drawn in pink and Squares in green, each one
        starting at its own x/y position. Everything is scaled by the
        same factor so the shapes fill the window and keep their
        proportions. Click the window to close it.

        Args:
            list_rectangles (list): a list of Rectangle instances.
            list_squares (list): a list of Square instances.
        """
        import turtle

        screen = turtle.Screen()
        screen.title("Almost a circle")
        screen.bgcolor("#1e1e2e")

        pen = turtle.Turtle()
        pen.shape("turtle")
        pen.pensize(3)
        pen.speed(6)

        shapes = [(rect, "#f38ba8") for rect in list_rectangles or []]
        shapes += [(square, "#a6e3a1") for square in list_squares or []]

        margin = 40
        max_x = max([s.x + s.width for s, _ in shapes] or [1])
        max_y = max([s.y + s.height for s, _ in shapes] or [1])
        scale = min((screen.window_width() - 2 * margin) / max_x,
                    (screen.window_height() - 2 * margin) / max_y)
        left = margin - screen.window_width() / 2
        bottom = margin - screen.window_height() / 2

        for shape, color in shapes:
            pen.color(color)
            pen.penup()
            pen.goto(left + shape.x * scale, bottom + shape.y * scale)
            pen.pendown()
            for _ in range(2):
                pen.forward(shape.width * scale)
                pen.left(90)
                pen.forward(shape.height * scale)
                pen.left(90)

        pen.hideturtle()
        screen.exitonclick()
