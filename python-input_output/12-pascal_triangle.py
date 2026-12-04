#!/usr/bin/python3
"""Defines a function that builds Pascal's triangle."""


def pascal_triangle(n):
    """Return a list of lists of integers for Pascal's triangle of n.

    Args:
        n (int): the number of rows. An empty list is returned if n <= 0.
    """
    if n <= 0:
        return []
    triangle = [[1]]
    while len(triangle) < n:
        prev = triangle[-1]
        row = [1]
        for i in range(len(prev) - 1):
            row.append(prev[i] + prev[i + 1])
        row.append(1)
        triangle.append(row)
    return triangle
