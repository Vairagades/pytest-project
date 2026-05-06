import pytest

@pytest.fixture
def user():
    return "admin"

@pytest.fixture
def setup(user):
    return f"Login with {user}"