import pytest

from desk import create_app


@pytest.fixture
def app(tmp_path):
    # NOW fixes the desk's clock (clock.now()): Tuesday 24 November 2026, 10:00 in Bahrain.
    return create_app(
        {"TESTING": True, "DATABASE": str(tmp_path / "test.sqlite"), "NOW": "2026-11-24T10:00"}
    )


@pytest.fixture
def client(app):
    return app.test_client()
