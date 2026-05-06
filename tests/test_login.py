import pytest

@pytest.mark.smoke
@pytest.mark.parametrize("username,password,expected", [
    ("admin", "admin123", True),
    ("user", "wrong", False)
])
def test_login(username, password, expected):
    result = (username == "admin" and password == "admin123")
    assert result == expected