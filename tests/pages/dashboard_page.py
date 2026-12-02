from selenium.webdriver.common.by import By
from tests.pages.base_page import BasePage


class DashboardPage(BasePage):
    HEADING = (By.TAG_NAME, "h1")
    BALANCE_VALUE = (By.CSS_SELECTOR, ".card.text-bg-primary .card-text")
    INCOME_VALUE = (By.CSS_SELECTOR, ".card.text-bg-success .card-text")
    EXPENSE_VALUE = (By.CSS_SELECTOR, ".card.text-bg-danger .card-text")
    ADD_BUTTON = (By.CSS_SELECTOR, "a[href='/add']")
    HISTORY_BUTTON = (By.CSS_SELECTOR, "a[href='/history']")
    RECENT_ITEMS = (By.CSS_SELECTOR, "ul.list-group li.list-group-item")

    def load(self):
        return self.open("/")

    def heading_text(self):
        return self.find(self.HEADING).text

    def balance_text(self):
        return self.find(self.BALANCE_VALUE).text.strip()

    def income_text(self):
        return self.find(self.INCOME_VALUE).text.strip()

    def expense_text(self):
        return self.find(self.EXPENSE_VALUE).text.strip()

    def recent_transactions_text(self):
        self.find(self.HEADING)
        return [item.text for item in self.find_all(self.RECENT_ITEMS)]

    def go_to_add_transaction(self):
        self.click(self.ADD_BUTTON)

    def go_to_history(self):
        self.click(self.HISTORY_BUTTON)
