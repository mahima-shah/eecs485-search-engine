#!/usr/bin/env python3
"""Reduce 2."""

import sys
import itertools
import math


def reduce_one_group(key, group):
    """Group: lines for one word. compute IDF, re-print by docid."""
    _ = key

    docs = list(group)

    # load total number of docs
    with open("total_document_count.txt", "r", encoding="utf-8") as f:
        total_docs = int(f.read())

    doc_freq = len(docs)
    idf = math.log10(total_docs / doc_freq)

    for line in docs:
        word, rest = line.strip().split("\t")
        docid, termfreq = rest.split()
        print(f"{docid}\t{word} {termfreq} {idf}")


def keyfunc(line):
    """Key = word."""
    return line.split("\t")[0]


def main():
    """Group by word and reduce."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(key, group)


if __name__ == "__main__":
    main()
