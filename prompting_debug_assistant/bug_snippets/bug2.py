#!/usr/bin/python3
"""Compute the average of the positive numbers in a list."""


def average_positive(numbers)
    positives = [n for n in numbers if n > 0]
    if len(positives) == 0:
        return 0
    total = sum(positives
    return total / len(positives)


if __name__ == '__main__':
    print(average_positive([3, -1, 4, -5, 6]))
