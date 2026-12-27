"""Model (database) API for Search Server."""
import sqlite3
import heapq
import flask
import search


def dict_factory(cursor, row):
    """Convert a database row to a dictionary keyed on column name."""
    return {col[0]: row[idx] for idx, col in enumerate(cursor.description)}


def get_db():
    """Open a new db connection and store it in application context."""
    if 'sqlite_db' not in flask.g:
        # Load from the hardcoded search database
        db_filename = "var/search.sqlite3"
        flask.g.sqlite_db = sqlite3.connect(db_filename)
        flask.g.sqlite_db.row_factory = dict_factory
        flask.g.sqlite_db.execute("PRAGMA foreign_keys = ON")

    return flask.g.sqlite_db


@search.app.teardown_appcontext
def close_db(error):
    """Close the database connection at the end of a request."""
    assert error or not error  # Keeps linter happy
    sqlite_db = flask.g.pop('sqlite_db', None)
    if sqlite_db is not None:
        sqlite_db.commit()
        sqlite_db.close()


def get_summary(soup):
    """Extract and truncate a summary paragraph from the parsed HTML."""
    summary = ""
    p_elts = soup.find_all("p", class_=False)
    for p in p_elts:
        p = p.text
        if p.strip() and len(p) > 50:
            summary = p.strip()[0:247]
            summary = summary.replace("\n", " ")
            summary += "..."
            break
    return summary


def merge_results(results_lists):
    """
    Merge search results from multiple index servers.

    Args:
        results_lists: List of responses from index servers. Each response is a
                       dictionary like {"hits": [{docid, score}, ...]}.

    Returns:
        A single sorted list of merged hits, highest score first.
    """
    # Extract the "hits" list from each non-empty result
    cleaned = [
        result["hits"] for result in results_lists
        if result and "hits" in result
        ]

    # Decorate hits to sort by negative score (because heapq is ascending)
    decorated = [
        [(-hit["score"], hit) for hit in hits]
        for hits in cleaned
    ]

    # Merge and undecorate
    merged = heapq.merge(*decorated)
    return [hit for _, hit in merged]
