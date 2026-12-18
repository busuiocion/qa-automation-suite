from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.contact_form import ContactForm
from pages.faq import Faq
from pages.services_page import ServicesPage


class HomePage(BasePage):
    path = "/"

    # locators, all in one place
    NAV_SERVICES = (By.CSS_SELECTOR, "nav[aria-label='Primary'] a[href='/services']")
    HEADING = (By.TAG_NAME, "h1")

    # sections that only live on the homepage
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.faq = Faq(driver)
        self.contact = ContactForm(driver, timeout)

    def heading_text(self):
        return self.find(self.HEADING).text

    # clicking Services takes you to a different page, so return that page
    def go_to_services(self):
        self.click(self.NAV_SERVICES)
        return ServicesPage(self.driver)
