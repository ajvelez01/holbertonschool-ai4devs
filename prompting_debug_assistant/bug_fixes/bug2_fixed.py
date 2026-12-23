#!/usr/bin/python3
"""Compute the average of the positive numbers in a list."""


def average_positive(numbers):
    """Return the average of the positive numbers, or 0 if there are none."""
    positives = [n for n in numbers if n > 0]
    if len(positives) == 0:
        return 0
    total = sum(positives)
    return total / len(positives)


if __name__ == '__main__':
    assert abs(average_positive([3, -1, 4, -5, 6]) - 13 / 3) < 1e-9
    assert average_positive([-1, -2]) == 0
    assert average_positive([]) == 0
    assert average_positive([5]) == 5
    print("bug2_fixed: all tests passed")
