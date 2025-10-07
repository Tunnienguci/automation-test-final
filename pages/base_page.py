from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.wait_short = WebDriverWait(driver, 3)  # Short timeout for popups/alerts

    def open(self, url: str):
        self.driver.get(url)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except Exception:
            # JS fallback if native click fails due to overlays
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, text: str, clear: bool = True):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        if clear:
            el.clear()
        el.send_keys(text)

    def get_text(self, locator) -> str:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def is_visible(self, locator) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False
            
    def find_element(self, locator):
        """Find an element by locator."""
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        """Find multiple elements by locator."""
        return self.driver.find_elements(*locator)
