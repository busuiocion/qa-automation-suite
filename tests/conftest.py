import os

import pytest
import pytest_html
import requests
from selenium import webdriver
from selenium.common.exceptions import WebDriverException


# one chrome per test, closed even if the test fails
@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    # turn off animations so axe never checks text mid fade-in
    options.add_argument("--force-prefers-reduced-motion")

    # github runner has no display, so run headless there
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


# one http session for all API tests, reuses the connection so they run faster
@pytest.fixture(scope="session")
def api():
    with requests.Session() as session:
        session.headers["Accept"] = "application/json"
        yield session


# when a ui test fails, put a screenshot of the browser into the html report
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")
    if report.when == "call" and report.failed and driver:
        extras = getattr(report, "extras", [])
        # browser can already be dead here, don't let that hide the real failure
        try:
            extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
        except WebDriverException:
            pass
        report.extras = extras
