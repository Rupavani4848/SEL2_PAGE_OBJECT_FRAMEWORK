from selenium.webdriver.common.by import By
from src.utils.waits import wait_for, click

class DashboardPage:

    SUCCESS_MSG = (By.ID, "flash")
    LOGOUT_BTN = (By.CSS_SELECTOR, "a[href='/logout']")

    def __init__(self, driver):
        self.driver = driver

    def is_logged_in(self):
        return "You logged into a secure area!" in \
               wait_for(self.driver, self.SUCCESS_MSG).text

    def logout(self):
        click(self.driver, self.LOGOUT_BTN)