#!/usr/bin/python3
"""Return the last n items of a list."""


def last_n(items, n):
    """Return a list with the last n elements of items."""
    start = len(items) - n - 1
    return items[start:]


if __name__ == '__main__':
    numbers = [10, 20, 30, 40, 50]
    print(last_n(numbers, 2))
    print(last_n(numbers, 5))
