import pytest

from pages.home_page import HomePage


@pytest.fixture
def home(driver):
    return HomePage(driver).open()


# nothing expanded on page load
def test_faq_items_start_closed(home):
    items = home.faq.items()
    assert items, "no FAQ items found"
    assert not any(home.faq.is_open(i) for i in items)


# click opens, second click closes
def test_click_opens_and_closes(home):
    first = home.faq.items()[0]
    home.faq.click(first)
    assert home.faq.is_open(first)

    home.faq.click(first)
    assert not home.faq.is_open(first)


# works without a mouse too
def test_enter_key_opens_item(home):
    first = home.faq.items()[0]
    home.faq.press_enter(first)
    assert home.faq.is_open(first)


pytestmark = pytest.mark.ui
