#!/usr/bin/python3
"""Add a tag to a list of tags and return a list with the tag."""


def add_tag(tag, tags=None):
    """Append tag to tags and return the list. A new list is used when none is given."""
    if tags is None:
        tags = []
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
    assert first['tags'] == ['report']
    assert second['tags'] == ['report']
    assert first['tags'] is not second['tags']
    assert add_tag('urgent') == ['urgent']
    existing = ['a']
    assert add_tag('b', existing) == ['a', 'b']
    print("bug5_fixed: all tests passed")
