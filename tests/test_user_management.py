from playwright.sync_api import sync_playwright
from pages.login import LoginPage
from pages.user_management import UserManagementPage


def test_tc01_login_and_navigate_to_admin():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        LoginPage(page).login()
        UserManagementPage(page).navigate_to_admin()

        browser.close()


def test_tc02_open_add_user_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        LoginPage(page).login()
        admin = UserManagementPage(page)
        admin.navigate_to_admin()
        admin.open_add_user_page()

        assert page.locator("text=Add User").is_visible()

        browser.close()
