from selenium.webdriver.common.by import By
from .base_page import BasePage

class CartPage(BasePage):
    CART_ITEM = (By.CSS_SELECTOR, ".cart_item")
    CHECKOUT_BTN = (By.ID, "checkout")  # ID matches Sauce Labs cart page
    REMOVE_BTN_TEMPLATE = "//div[contains(@class, 'cart_item')]//div[@class='inventory_item_name' and text()='{}']/../following-sibling::div//button[contains(@id, 'remove')]"
    ITEM_TEMPLATE = "//div[contains(@class, 'cart_item')]//div[@class='inventory_item_name' and text()='{}']"

    def item_exists(self, name: str) -> bool:
        """Check if an item exists in the cart by its name."""
        locator = (By.XPATH, self.ITEM_TEMPLATE.format(name))
        return self.is_visible(locator)

    def click_checkout(self):
        """Click the checkout button."""
        self.click(self.CHECKOUT_BTN)

    def remove_item(self, name: str):
        """Remove an item from the cart by its name."""
        remove_btn = (By.XPATH, self.REMOVE_BTN_TEMPLATE.format(name))
        self.click(remove_btn)

    def get_item_count(self) -> int:
        """Get the number of items in cart."""
        return len(self.find_elements(self.CART_ITEM))

    def get_item_names(self):
        items = self.find_elements(self.CART_ITEM)
        names = []
        for it in items:
            try:
                names.append(it.find_element(By.CLASS_NAME, "inventory_item_name").text)
            except Exception:
                continue
        return names
