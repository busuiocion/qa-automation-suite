from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from sitepages import BASE_URL


# click Services in the main nav and make sure we land on the services page
def test_services_link_opens_services_page(driver):
    driver.get(BASE_URL)
    driver.find_element(By.LINK_TEXT, "Services").click()

    # wait for navigation instead of sleeping
    WebDriverWait(driver, 10).until(EC.url_contains("/services"))
    assert "/services" in driver.current_url