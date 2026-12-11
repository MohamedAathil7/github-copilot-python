"""Flask application factory."""

from flask import Flask

from game_store import GameStore
from routes.api import api


def create_app() -> Flask:
    """Create and configure a Flask application."""
    app = Flask(__name__)
    app.extensions["game_store"] = GameStore()
    app.register_blueprint(api)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)