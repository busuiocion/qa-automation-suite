import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://conformaccess.net"

@pytest.fixture

def test_page_title_contains_brand(driver):
    driver.get(BASE_URL)
    assert "Conforma Access" in driver.title


def test_page_title_contains_brand(driver):
    driver.get(BASE_URL)
    assert "Conforma Access" in driver.title


def test_page_has_exactly_one_h1(driver):
    driver.get(BASE_URL)
    headings = driver.find_elements(By.TAG_NAME, "h1")
    assert len(headings) == 1
    assert headings[0].text.strip() != ""


def test_skip_link_exists(driver):
    driver.get(BASE_URL)
    skip = driver.find_element(By.CSS_SELECTOR, "a.skip-link")
    assert skip.get_attribute("href").endswith("#main")


def test_services_link_opens_services_page(driver):
    driver.get(BASE_URL)
    driver.find_element(By.LINK_TEXT, "Services").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/services"))
    assert "/services" in driver.current_url