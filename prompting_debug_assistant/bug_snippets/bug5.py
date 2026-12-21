#!/usr/bin/python3
"""Add a tag to a list of tags and return a list with the tag."""


def add_tag(tag, tags=[]):
    """Append tag to tags and return the list."""
    if tag not in tags:
        tags.append(tag)
    return tags


def build_report(title):
    """Return a report dictionary with its own tags."""
    report = {'title': title, 'tags': add_tag('report')}
    return report


if __name__ == '__main__':
    first = build_report('Sales')
    second = build_report('Support')
    print(first)
    print(second)
    print(add_tag('urgent'))
