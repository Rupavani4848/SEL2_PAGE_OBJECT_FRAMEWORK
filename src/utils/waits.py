from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_for(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

def click(driver, locator):
    element = wait_for(driver, locator)
    element.click()

def type_text(driver, locator, text):
    element = wait_for(driver, locator)
    element.clear()
    element.send_keys(text)