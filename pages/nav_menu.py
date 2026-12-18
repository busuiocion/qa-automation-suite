from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


# main nav, on every page. under 960px wide it collapses behind the menu button
class NavMenu:
    TOGGLE = (By.CSS_SELECTOR, "button.nav-toggle")
    PANEL = (By.ID, "primary-nav")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # the menu button, once it's ready to click
    def toggle_button(self):
        return self.wait.until(EC.element_to_be_clickable(self.TOGGLE))

    # what the button tells screen readers
    def is_expanded(self):
        return self.toggle_button().get_attribute("aria-expanded") == "true"

    # what's actually on screen
    def panel_visible(self):
        return self.driver.find_element(*self.PANEL).is_displayed()

    # open/close wait for the panel, so the test never checks too early
    def open(self):
        self.toggle_button().click()
        self.wait.until(EC.visibility_of_element_located(self.PANEL))

    def close(self):
        self.toggle_button().click()
        self.wait.until(EC.invisibility_of_element_located(self.PANEL))

    # escape goes to whatever has focus, like a real keyboard user
    def close_with_escape(self):
        self.driver.switch_to.active_element.send_keys(Keys.ESCAPE)
        self.wait.until(EC.invisibility_of_element_located(self.PANEL))

    # only looks inside the menu, so it can't hit the footer link by mistake
    def click_link(self, text):
        panel = self.driver.find_element(*self.PANEL)
        panel.find_element(By.LINK_TEXT, text).click()
