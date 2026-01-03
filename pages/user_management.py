from playwright.sync_api import Page

class UserManagementPage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to_admin(self):
        self.page.click("text=Admin")
        self.page.wait_for_selector("text=User Management")

    def open_add_user_page(self):
        self.page.click("button:has-text('Add')")
        self.page.wait_for_selector("text=Add User")
