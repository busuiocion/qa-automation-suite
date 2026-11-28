import os
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")   # same desktop size as before

    # GitHub Actions sets an environment variable CI=true on its runners.
    # If we're there, run Chrome without a window.
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")             # needed inside CI containers
        options.add_argument("--disable-dev-shm-usage")  # avoids crashes from small shared memory

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()