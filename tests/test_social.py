import pytest
from pages.social import socialpage

@pytest.mark.smoke
def test_social_media_clicking(page):
    social1=socialpage(page)
    social1.social_media_clicking()