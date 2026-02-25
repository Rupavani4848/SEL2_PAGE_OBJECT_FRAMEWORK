from selenium.webdriver.common.by import By
from src.utils.waits import click, type_text
from src.utils.decorators import capture_screenshot_on_fail

class LoginPage:

    URL = "https://the-internet.herokuapp.com/login"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    @capture_screenshot_on_fail
    def login(self, username, password):
        type_text(self.driver, self.USERNAME, username)
        type_text(self.driver, self.PASSWORD, password)
        click(self.driver, self.LOGIN_BTN)