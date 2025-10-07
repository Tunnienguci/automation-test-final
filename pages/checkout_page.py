from selenium.webdriver.common.by import By
from .base_page import BasePage

class CheckoutPage(BasePage):
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    ZIP = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def fill_information(self, first: str, last: str, postal: str):
        """Fill out checkout information form."""
        self.type(self.FIRST, first)
        self.type(self.LAST, last)
        self.type(self.ZIP, postal)

    def click_continue(self):
        """Click continue button."""
        self.click(self.CONTINUE)

    def click_finish(self):
        """Click finish button to complete order."""
        self.click(self.FINISH)

    def get_confirmation_message(self) -> str:
        """Get the order confirmation message."""
        return self.find_element(self.COMPLETE_HEADER).text

    def get_error_message(self) -> str:
        """Get error message text if present."""
        return self.find_element(self.ERROR_MESSAGE).text
