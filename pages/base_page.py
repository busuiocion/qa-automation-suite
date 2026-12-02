from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.nav_menu import NavMenu

BASE_URL = "https://conformaccess.net"


# shared stuff every page needs: opening it, and finding/clicking with a wait built in
class BasePage:
    path = "/"

    # every page gets the nav menu, it's on all of them
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.nav = NavMenu(driver, timeout)

    def open(self):
        self.driver.get(BASE_URL + self.path)
        return self

    # wait until it's visible, so tests never race the page
    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # true once the browser is on this page's path
    def is_open(self):
        return self.wait.until(EC.url_contains(self.path))