import pytest
from pages.verticalpage import verticalpage

@pytest.mark.smoke
def test_trading_clicking(page):
    Vertical1=verticalpage(page)
    Vertical1.trading_submenu_clicking()

@pytest.mark.smoke
def test_retail_clicking(page):
    retail1=verticalpage(page)
    retail1.retail_submenu_clicking()

@pytest.mark.smoke
def test_health_clicking(page):
    health1=verticalpage(page)
    health1.health_submenu_clicking()

@pytest.mark.smoke
def test_fintech_clicking(page):
    fintech1=verticalpage(page)
    fintech1.fintech_submenu_clicking()

@pytest.mark.smoke
def test_custom_clicking(page):
    custom1=verticalpage(page)
    custom1.custom_submenu_clicking()
