#!/usr/bin/python3
"""Lazy matrix multiplication module.

This module supplies one function, lazy_matrix_mul(), that returns
the matrix product of two matrices using NumPy.
"""
import numpy as np


def lazy_matrix_mul(m_a, m_b):
    """Return the product of the matrices m_a and m_b using NumPy.

    Errors are the ones NumPy raises for invalid input.
    """
    return np.matmul(m_a, m_b)
