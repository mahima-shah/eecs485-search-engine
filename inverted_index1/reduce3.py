#!/usr/bin/env python3
"""Reduce 3."""

import sys
import itertools
# import math


def reduce_one_group(key, group):
    """Group by docid. compute normalization and emit segmented output."""
    lines = list(group)
    tfidf_squared_sum = 0.0

    # first pass: compute norm
    for line in lines:
        _, rest = line.strip().split("\t")
        word, tf_str, idf_str = rest.split()
        tf = float(tf_str)
        idf = float(idf_str)
        tfidf_squared_sum += (tf * idf) ** 2

    norm = tfidf_squared_sum ** 0.5

    # second pass: emit with norm and segment id
    for line in lines:
        _, rest = line.strip().split("\t")
        word, tf_str, idf_str = rest.split()
        segment = int(key) % 3
        print(f"{segment}\t{key} {word} {idf_str} {tf_str} {norm}")


def keyfunc(line):
    """Key = docid."""
    return line.split("\t")[0]


def main():
    """Group by docid."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(key, group)


if __name__ == "__main__":
    main()
