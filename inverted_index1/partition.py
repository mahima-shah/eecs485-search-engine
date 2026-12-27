#!/usr/bin/env -S python3 -u
"""Custom partitioner for segmenting inverted index by doc_id % 3."""

import sys

for line in sys.stdin:
    key, _, _ = line.partition("\t")
    print(int(key))
