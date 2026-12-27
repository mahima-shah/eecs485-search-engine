#!/usr/bin/env python3
"""Reduce 4."""

import sys
import itertools


def reduce_one_group(_, group):
    """Group: all lines for one segment, output: word -> [docid tf norm ..]."""
    word_map = {}

    for line in group:
        # line: segment<TAB>docid word idf termfreq norm
        _, rest = line.strip().split("\t")
        docid, word, idf, tf, norm = rest.split()

        if word not in word_map:
            word_map[word] = {
                "idf": idf,
                "postings": []
            }

        word_map[word]["postings"].append((docid, tf, norm))

    # sort terms alphabetically and docids as strings
    for word in sorted(word_map):
        idf = word_map[word]["idf"]
        postings = sorted(word_map[word]["postings"], key=lambda x: x[0])
        output = f"{word} {idf}"
        for docid, tf, norm in postings:
            output += f" {docid} {tf} {norm}"
        print(output)


def keyfunc(line):
    """Group by segment (but we discard this key)."""
    return line.split("\t")[0]


def main():
    """Group by segment_id."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(key, group)


if __name__ == "__main__":
    main()
