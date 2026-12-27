#!/usr/bin/env python3
"""Reduce 0."""

import sys
import itertools


def reduce_one_group(key, group):
    """Reduce one group."""
    _ = key
    total = 0
    for line in group:
        _, value = line.strip().split("\t")
        total += int(value)
    print(total)


def keyfunc(line):
    """Return key from TAB-delimited key-value pair."""
    return line.strip().split("\t")[0]


def main():
    """Group lines by key and reduce each group."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(key, group)


if __name__ == "__main__":
    main()
