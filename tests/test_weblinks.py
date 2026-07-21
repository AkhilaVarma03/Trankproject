import pytest
from pages.weblinks import weblinkspage

@pytest.mark.mobile
def test_weblinks_clicking(page):
    weblinks1=weblinkspage(page)
    weblinks1.webdevelopment_click()

@pytest.mark.mobile
def test_ui_ux_design_clicking(page):
    weblinks2=weblinkspage(page)
    weblinks2.ui_ux_design_click()

@pytest.mark.mobile
def test_app_development_clicking(page):
    weblinks3=weblinkspage(page)
    weblinks3.app_development_click()

@pytest.mark.mobile
def test_graphic_design_clicking(page):
    weblinks4=weblinkspage(page)
    weblinks4.graphic_design_click()