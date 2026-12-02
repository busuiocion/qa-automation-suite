from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

FIELDS = ("cf-name", "cf-email", "cf-message")


# contact form on the homepage. tests only submit it with bad data,
# a valid submit sends a real email
class ContactForm:
    SUBMIT = (By.CSS_SELECTOR, "#contact-form button[type='submit']")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # fill only what's passed in, anything else stays empty
    def fill(self, name="", email="", message=""):
        for field_id, value in zip(FIELDS, (name, email, message)):
            field = self.driver.find_element(By.ID, field_id)
            field.clear()
            if value:
                field.send_keys(value)

    def type_into(self, field_id, text):
        self.driver.find_element(By.ID, field_id).send_keys(text)

    # scroll to the button first, the floating "Get a quote" button can cover it
    def submit_expecting_errors(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SUBMIT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'})", button)
        button.click()
        self.wait.until(lambda d: any(self.error_text(f) for f in FIELDS))

    # error text under a field, empty string when there's none
    def error_text(self, field_id):
        return self.driver.find_element(By.ID, f"{field_id}-err").text.strip()

    def is_invalid(self, field_id):
        return self.driver.find_element(By.ID, field_id).get_attribute("aria-invalid") == "true"

    def described_by(self, field_id):
        return self.driver.find_element(By.ID, field_id).get_attribute("aria-describedby")

    def focused_id(self):
        return self.driver.switch_to.active_element.get_attribute("id")