import pytest

import app as app_module


@pytest.fixture
def client():
    """Return a Flask test client with a fresh game store."""
    app = app_module.create_app()
    app.config.update(TESTING=True)
    return app.test_client()
