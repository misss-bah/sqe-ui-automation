from selenium.webdriver.common.by import By
from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    HEADING = (By.TAG_NAME, "h1")
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "form button[type='submit']")

    def load(self):
        return self.open("/login")

    def heading_text(self):
        return self.find(self.HEADING).text

    def login(self, username, password):
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click_and_wait_for_reload(self.SUBMIT_BUTTON)
