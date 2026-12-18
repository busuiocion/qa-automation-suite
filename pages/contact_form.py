import json

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

FIELDS = ("cf-name", "cf-email", "cf-message")
API_PATH = "/api/contact"

# swaps window.fetch for the contact endpoint only: records the JSON body and
# answers with the given status/body, so a valid submit never sends a real email
_STUB_FETCH = """
const [path, status, body] = arguments;
window.__contactRequests = [];
const realFetch = window.fetch;
window.fetch = function (url, opts) {
    if (String(url).includes(path)) {
        window.__contactRequests.push(JSON.parse((opts && opts.body) || "null"));
        return Promise.resolve(new Response(body, {
            status: status, headers: {"Content-Type": "application/json"}
        }));
    }
    return realFetch.apply(this, arguments);
};
"""


# contact form on the homepage. the page posts to /api/contact, which sends a real
# email, so tests call stub_api() first and the endpoint is also blocked at network level
class ContactForm:
    FORM = (By.ID, "contact-form")
    SUBMIT = (By.CSS_SELECTOR, "#contact-form button[type='submit']")
    STATUS = (By.ID, "cf-status")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # fill only what's passed in, anything else stays empty
    def fill(self, name="", email="", message=""):
        for field_id, value in zip(FIELDS, (name, email, message), strict=True):
            field = self.driver.find_element(By.ID, field_id)
            field.clear()
            if value:
                field.send_keys(value)

    def type_into(self, field_id, text):
        self.driver.find_element(By.ID, field_id).send_keys(text)

    def value(self, field_id):
        return self.driver.find_element(By.ID, field_id).get_attribute("value")

    # instant scroll to the button, then click it
    def submit(self):
        button = self.wait.until(EC.element_to_be_clickable(self.SUBMIT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'})", button)
        button.click()

    def submit_expecting_errors(self):
        self.submit()
        self._wait_for_errors()

    # keyboard users submit with Enter from a text input
    def submit_with_enter(self, field_id="cf-name"):
        self.driver.find_element(By.ID, field_id).send_keys(Keys.ENTER)
        self._wait_for_errors()

    def _wait_for_errors(self):
        self.wait.until(lambda d: any(self.error_text(f) for f in FIELDS))

    # error text under a field, empty string when there's none
    def error_text(self, field_id):
        return self.driver.find_element(By.ID, f"{field_id}-err").text.strip()

    def is_invalid(self, field_id):
        return self.driver.find_element(By.ID, field_id).get_attribute("aria-invalid") == "true"

    def described_by(self, field_id):
        return (self.driver.find_element(By.ID, field_id).get_attribute("aria-describedby") or "").split()

    def focused_id(self):
        return self.driver.switch_to.active_element.get_attribute("id")

    # --- submitting without a real email ---

    def stub_api(self, status=200, body=None):
        body = json.dumps({"ok": True} if body is None else body)
        self.driver.execute_script(_STUB_FETCH, API_PATH, status, body)

    # JSON bodies the form tried to POST since stub_api()
    def sent_requests(self):
        return self.driver.execute_script("return window.__contactRequests || []")

    # waits for the status line to settle on is-success or is-error, returns (state, text)
    def wait_for_result(self):
        status = self.driver.find_element(*self.STATUS)
        self.wait.until(lambda d: {"is-success", "is-error"} & set(status.get_attribute("class").split()))
        state = "success" if "is-success" in status.get_attribute("class") else "error"
        return state, status.text.strip()

    def submit_button(self):
        return self.driver.find_element(*self.SUBMIT)
