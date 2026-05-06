import pytest

@pytest.mark.skip(reason="Feature not ready")
def test_skip():
    assert False

@pytest.mark.xfail(reason="Known bug")
def test_expected_fail():
    assert False