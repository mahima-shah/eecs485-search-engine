"""View logic for search results rendering in the Search server."""

import sqlite3
import threading
from pathlib import Path

import requests
from flask import render_template, request

from search.model import merge_results
import search.views

DB_PATH = Path("var/search.sqlite3")


def fetch_from_server(query, weight, url, results_list, index):
    """Fetch search results from a specific index server."""
    try:
        resp = requests.get(url, params={"q": query, "w": weight}, timeout=3)
        if resp.status_code == 200:
            results_list[index] = resp.json()
        else:
            results_list[index] = []
    except requests.RequestException:
        results_list[index] = []


@search.app.route("/")
def index_view():
    """Render homepage with merged search results and metadata."""
    query = request.args.get("q", "").strip()
    weight = float(request.args.get("w", 0.5))
    results = []
    urls = search.app.config["SEARCH_INDEX_SEGMENT_API_URLS"]

    if query:
        thread_results = [None] * len(urls)
        threads = []

        for i, url in enumerate(urls):
            t = threading.Thread(
                target=fetch_from_server,
                args=(query, weight, url, thread_results, i)
            )
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        merged = merge_results(thread_results)
        top_10 = sorted(merged, key=lambda x: -x['score'])[:10]

        with sqlite3.connect(DB_PATH) as con:
            con.row_factory = sqlite3.Row
            cur = con.cursor()
            for hit in top_10:
                cur.execute(
                    "SELECT * FROM documents WHERE docid = ?",
                    (hit["docid"],)
                    )
                row = cur.fetchone()
                if row:
                    results.append({
                        "docid": hit["docid"],
                        "score": hit["score"],
                        "title": row["title"],
                        "url": row["url"],
                        "summary": row["summary"] or "No summary available"
                    })

    return render_template(
        "index.html", query=query, weight=weight, results=results)
