#!/usr/bin/python3
"""Return the last n items of a list."""


def last_n(items, n):
    """Return a list with the last n elements of items."""
    return items[len(items) - n:]


if __name__ == '__main__':
    numbers = [1, 2, 3, 4, 5]
    assert last_n(numbers, 3) == [3, 4, 5]
    assert last_n(numbers, 2) == [4, 5]
    assert last_n(numbers, 0) == []
    assert last_n(numbers, 5) == [1, 2, 3, 4, 5]
    assert last_n([], 0) == []
    print("bug1_fixed: all tests passed")
