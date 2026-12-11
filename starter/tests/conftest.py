import pytest

import app as app_module


@pytest.fixture
def client():
    """Return a Flask test client with a reset in-memory game."""
    app_module.CURRENT.clear()
    app_module.CURRENT.update({"puzzle": None, "solution": None})
    app_module.app.config.update(TESTING=True)
    return app_module.app.test_client()
