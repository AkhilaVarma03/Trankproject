import pytest
from pages.about import aboutpage

@pytest.mark.smoke
def test_header_clicking(page):
    header1=aboutpage(page)
    header1.about_clicking()


@pytest.mark.smoke
def test_contact_clicking(page):
    header1=aboutpage(page)
    header1.contact_form_filling()