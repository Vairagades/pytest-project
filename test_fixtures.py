import pytest

@pytest.fixture(params=["admin", "user", "guest"])
def user(request):
    return request.param

def test_users(user):
    assert user in ["admin", "user", "guest"]