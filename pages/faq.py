from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# FAQ section on the homepage, each question is a <details> element
class Faq:
    ITEMS = (By.CSS_SELECTOR, "#faq details")

    def __init__(self, driver):
        self.driver = driver

    def items(self):
        return self.driver.find_elements(*self.ITEMS)

    # details has a real "open" property, true when expanded
    def is_open(self, item):
        return item.get_property("open")

    # instant scroll, the site's smooth scroll makes clicks miss
    def click(self, item):
        summary = item.find_element(By.TAG_NAME, "summary")
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'})", summary)
        summary.click()

    # open with the keyboard, like a keyboard-only user would
    def press_enter(self, item):
        item.find_element(By.TAG_NAME, "summary").send_keys(Keys.ENTER)
