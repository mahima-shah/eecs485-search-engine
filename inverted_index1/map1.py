#!/usr/bin/env python3
"""Map 1."""

import sys
import os
import re
import bs4

STOPWORDS_PATH = os.path.join(os.path.dirname(__file__), "stopwords.txt")

# load stopwords
with open(STOPWORDS_PATH, "r", encoding="utf-8") as f:
    STOPWORDS = set(line.strip().casefold() for line in f)

HTML = ""
for line in sys.stdin:
    HTML += line
    if "</html>" not in line:
        continue

    soup = bs4.BeautifulSoup(HTML, "html.parser")
    HTML = ""  # Reset for next doc

    # extract doc ID
    doc_id = soup.find("meta", attrs={"eecs485_docid": True})["eecs485_docid"]

    # extract text
    content = soup.find("html").get_text(separator=" ", strip=True)
    content = re.sub(r"[^a-zA-Z0-9 ]+", "", content).casefold()
    words = content.split()

    for word in words:
        if word and word not in STOPWORDS:
            print(f"{doc_id}\t{word}")
