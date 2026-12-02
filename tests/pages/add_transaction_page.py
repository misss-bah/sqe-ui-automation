from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from tests.pages.base_page import BasePage


class AddTransactionPage(BasePage):
    AMOUNT_INPUT = (By.NAME, "amount")
    CATEGORY_INPUT = (By.NAME, "category")
    TYPE_SELECT = (By.NAME, "type")
    DATE_INPUT = (By.NAME, "date")
    NOTE_INPUT = (By.NAME, "note")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "form button[type='submit']")

    def load(self):
        return self.open("/add")

    def submit_transaction(self, amount, category, tx_type, date="2026-12-01", note=""):
        self.type_text(self.AMOUNT_INPUT, amount)
        self.type_text(self.CATEGORY_INPUT, category)
        Select(self.find(self.TYPE_SELECT)).select_by_value(tx_type)
        self.set_date(self.DATE_INPUT, date)
        if note:
            self.type_text(self.NOTE_INPUT, note)
        self.click(self.SUBMIT_BUTTON)
