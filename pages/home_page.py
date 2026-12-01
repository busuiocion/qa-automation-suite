from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.services_page import ServicesPage


class HomePage(BasePage):
    path = "/"

    # locators, all in one place
    NAV_SERVICES = (By.CSS_SELECTOR, "nav[aria-label='Primary'] a[href='/services']")
    HEADING = (By.TAG_NAME, "h1")

    def heading_text(self):
        return self.find(self.HEADING).text

    # clicking Services takes you to a different page, so return that page
    def go_to_services(self):
        self.click(self.NAV_SERVICES)
        return ServicesPage(self.driver)