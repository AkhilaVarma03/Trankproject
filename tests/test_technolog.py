import pytest
from pages.technology import technologypage

@pytest.mark.trading
def test_ecomdev_clicking(page):
    ecomdev1=technologypage(page)
    ecomdev1.ecomdev_clicking()

@pytest.mark.smoke
def test_mobile_clicking(page):
    mobile1=technologypage(page)
    mobile1.mobile_clicking()

