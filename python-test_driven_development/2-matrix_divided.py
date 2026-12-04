#!/usr/bin/python3
"""Matrix division module.

This module supplies one function, matrix_divided(), that divides
every element of a matrix by a number.
"""


def matrix_divided(matrix, div):
    """Return a new matrix with every element of matrix divided by div.

    Each result is rounded to 2 decimal places.

    Raises:
        TypeError: if matrix is not a list of lists of integers/floats,
            if its rows are not all the same size, or if div is not a
            number.
        ZeroDivisionError: if div is 0.
    """
    msg = "matrix must be a matrix (list of lists) of integers/floats"
    if (not isinstance(matrix, list) or matrix == [] or
            not all(isinstance(row, list) for row in matrix) or
            not all(isinstance(num, (int, float))
                    for row in matrix for num in row)):
        raise TypeError(msg)

    if not all(len(row) == len(matrix[0]) for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")

    if not isinstance(div, (int, float)):
        raise TypeError("div must be a number")

    if div == 0:
        raise ZeroDivisionError("division by zero")

    return [[round(num / div, 2) for num in row] for row in matrix]
