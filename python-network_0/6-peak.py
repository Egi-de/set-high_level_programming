#!/usr/bin/python3
"""Find a peak in a list of unsorted integers.

A peak is an element that is not smaller than its neighbours. The
search halves the list at every step, so it runs in O(log(n)) time
instead of looking at every number.
"""


def find_peak(list_of_integers):
    """Return a peak of list_of_integers, or None if the list is empty.

    At each step the middle element is compared with its right
    neighbour. If the right neighbour is bigger, the numbers rise to the
    right and a peak must lie there; otherwise a peak lies at the middle
    element or to its left. The search range halves until one element
    is left, and that element is a peak.
    """
    if not list_of_integers:
        return None
    low, high = 0, len(list_of_integers) - 1
    while low < high:
        mid = (low + high) // 2
        if list_of_integers[mid] < list_of_integers[mid + 1]:
            low = mid + 1
        else:
            high = mid
    return list_of_integers[low]
