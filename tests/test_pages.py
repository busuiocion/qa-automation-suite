import pytest
from selenium.webdriver.common.by import By
from sitepages import BASE_URL, get_site_pages

PAGES = get_site_pages()


# basic structure and seo checks, run on every page in the sitemap
@pytest.mark.parametrize("path", PAGES)
def test_page_basics(driver, path):
    driver.get(BASE_URL + path)

    # title and language
    assert "Conforma Access" in driver.title, f"{path}: title is '{driver.title}'"
    lang = driver.find_element(By.TAG_NAME, "html").get_attribute("lang")
    assert lang == "en", f"{path}: lang is '{lang}'"

    # one main heading per page
    h1s = driver.find_elements(By.TAG_NAME, "h1")
    assert len(h1s) == 1, f"{path}: found {len(h1s)} h1 elements"

    # meta description and skip link
    # find_elements so a missing tag gives a clear message instead of NoSuchElementException
    desc = driver.find_elements(By.CSS_SELECTOR, 'meta[name="description"]')
    assert desc and desc[0].get_attribute("content").strip(), f"{path}: missing meta description"

    # skip link only needed when there's a nav to skip past,
    # the sample report and checklist are standalone docs with no nav
    if driver.find_elements(By.TAG_NAME, "nav"):
        skip = driver.find_elements(By.CSS_SELECTOR, "a.skip-link")
        assert skip, f"{path}: has a nav but no skip link"


pytestmark = pytest.mark.ui
