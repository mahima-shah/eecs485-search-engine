"""Flask app factory and view/model imports for the Search server."""
# search/__init__.py

from flask import Flask

app = Flask(__name__)

app.config.from_object('search.config')

import search.views  # noqa: E402  pylint: disable=wrong-import-position
import search.model  # noqa: E402  pylint: disable=wrong-import-position
