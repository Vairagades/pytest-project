import pytest

@pytest.mark.smoke
def test_smoke_case():
    assert True

@pytest.mark.regression
def test_regression_case():
    assert True

@pytest.mark.sanity
def test_sanity_case():
    assert True