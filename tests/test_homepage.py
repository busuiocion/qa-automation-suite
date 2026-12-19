import pytest

from pages.home_page import HomePage


# main nav takes you to the services page
@pytest.mark.smoke
def test_services_link_opens_services_page(driver):
    services = HomePage(driver).open().go_to_services()
    assert services.is_open()


# homepage has a real heading, not an empty h1
@pytest.mark.smoke
def test_homepage_heading_not_empty(driver):
    heading = HomePage(driver).open().heading_text()
    assert heading.strip()


pytestmark = pytest.mark.ui
