from src.pages.login_page import LoginPage
from src.pages.dashboard_page import DashboardPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    dashboard = DashboardPage(driver)

    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    assert dashboard.is_logged_in()

def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("wrong", "wrong")

    assert "Your username is invalid!" in driver.page_source

def test_logout(driver):
    login_page = LoginPage(driver)
    dashboard = DashboardPage(driver)

    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    dashboard.logout()

    assert "You logged out" in driver.page_source