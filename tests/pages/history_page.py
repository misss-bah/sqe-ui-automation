from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.pages.base_page import BasePage


class HistoryPage(BasePage):
    FLASH_ALERT = (By.CSS_SELECTOR, ".alert.alert-success")
    TABLE_ROWS = (By.CSS_SELECTOR, "table tbody tr")
    EMPTY_MESSAGE = (By.XPATH, "//p[contains(text(), 'No transactions found.')]")
    BACK_BUTTON = (By.CSS_SELECTOR, "a[href='/']")

    def load(self):
        return self.open("/history")

    def flash_message(self):
        return self.find(self.FLASH_ALERT).text.strip()

    def row_texts(self):
        self.find(self.BACK_BUTTON)
        return [row.text for row in self.find_all(self.TABLE_ROWS)]

    def has_no_transactions_message(self):
        return self.find(self.EMPTY_MESSAGE).is_displayed()

    def click_edit_for_row(self, index=0):
        self.find_all(self.TABLE_ROWS)[index].find_element(By.CSS_SELECTOR, "a[href^='/edit/']").click()

    def click_delete_for_row(self, index=0):
        self.find_all(self.TABLE_ROWS)[index].find_element(By.CSS_SELECTOR, "a[href^='/delete/']").click()
        self.wait.until(EC.alert_is_present())
        self.driver.switch_to.alert.accept()
