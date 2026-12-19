import pytest

from pages.home_page import HomePage
from pages.services_page import ServicesPage


# phone-sized window, where the nav collapses behind the menu button
@pytest.fixture
def home(driver):
    driver.set_window_size(375, 812)
    return HomePage(driver).open()


# closed on page load, both for sighted and screen reader users
def test_menu_starts_closed(home):
    assert not home.nav.is_expanded()
    assert not home.nav.panel_visible()


# aria-expanded has to match what's on screen, screen readers rely on it
def test_open_menu(home):
    home.nav.open()
    assert home.nav.is_expanded()
    assert home.nav.panel_visible()


# second click closes it again
def test_close_menu_with_button(home):
    home.nav.open()
    home.nav.close()
    assert not home.nav.is_expanded()


# escape closes it and focus goes back to the button, not lost on the page
def test_escape_closes_menu_and_returns_focus(home, driver):
    home.nav.open()
    home.nav.close_with_escape()

    assert not home.nav.is_expanded()
    assert driver.switch_to.active_element == home.nav.toggle_button()


# picking a link takes you there and doesn't leave the menu hanging open
def test_menu_link_navigates_and_closes(home, driver):
    home.nav.open()
    home.nav.click_link("Services")

    assert ServicesPage(driver).is_open()
    assert not home.nav.panel_visible()


pytestmark = pytest.mark.ui
