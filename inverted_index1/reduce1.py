#!/usr/bin/env python3
"""Reduce 1."""

import sys
import itertools


def reduce_one_group(key, group):
    """Reduce one group."""
    term_freq = {}
    for line in group:
        _, word = line.strip().split("\t")
        term_freq[word] = term_freq.get(word, 0) + 1

    for word, freq in term_freq.items():
        print(f"{word}\t{key} {freq}")


def keyfunc(line):
    """Return key from TAB-delimited key-value pair."""
    return line.split("\t")[0]


def main():
    """Group lines by doc_id and process each group."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(key, group)


if __name__ == "__main__":
    main()
