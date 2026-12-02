from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from tests.pages.base_page import BasePage


class EditPage(BasePage):
    AMOUNT_INPUT = (By.NAME, "amount")
    CATEGORY_INPUT = (By.NAME, "category")
    TYPE_SELECT = (By.NAME, "type")
    DATE_INPUT = (By.NAME, "date")
    NOTE_INPUT = (By.NAME, "note")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "form button[type='submit']")

    def update_transaction(self, amount=None, category=None, tx_type=None, date=None, note=None):
        if amount is not None:
            self.type_text(self.AMOUNT_INPUT, amount)
        if category is not None:
            self.type_text(self.CATEGORY_INPUT, category)
        if tx_type is not None:
            Select(self.find(self.TYPE_SELECT)).select_by_value(tx_type)
        if date is not None:
            self.set_date(self.DATE_INPUT, date)
        if note is not None:
            self.type_text(self.NOTE_INPUT, note)
        self.click(self.SUBMIT_BUTTON)
