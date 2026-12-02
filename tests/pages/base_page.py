from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(
            driver, timeout, ignored_exceptions=(StaleElementReferenceException,)
        )

    def open(self, path="/"):
        self.driver.get(f"{self.base_url}{path}")
        return self

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def click_and_wait_for_reload(self, locator):
        """Click, then wait until the old page's element is gone (new page loaded)."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        self.wait.until(EC.staleness_of(element))

    def type_text(self, locator, text):
        elem = self.find(locator)
        elem.clear()
        elem.send_keys(str(text))

    def set_date(self, locator, iso_date):
        elem = self.find(locator)
        self.driver.execute_script(
            "arguments[0].value = arguments[1];"
            "arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
            elem,
            iso_date,
        )

    def wait_for_url_ends_with(self, suffix):
        self.wait.until(lambda d: d.current_url.rstrip("/").endswith(suffix.rstrip("/")))
