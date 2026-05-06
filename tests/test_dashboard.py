import pytest

@pytest.mark.regression
def test_dashboard_access(setup):
    assert setup == "Login with admin"