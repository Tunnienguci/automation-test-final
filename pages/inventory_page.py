from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "select[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.ID, "shopping_cart_container")
    ITEM = (By.CSS_SELECTOR, ".inventory_item")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")

    def add_item_by_name(self, name: str):
        """Add an item to cart by its name (Sauce Demo compatible)."""
        # Prefer data-test based selector, fallback to id-based relative search
        btn_data_test = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item')]" \
            f"[.//div[contains(@class,'inventory_item_name')][normalize-space(text())='{name}']]" \
            f"//button[starts-with(@data-test,'add-to-cart-') or starts-with(@id,'add-to-cart-')]"
        )
        try:
            self.click(btn_data_test)
        except Exception:
            # Fallback to previous structure-based locator
            btn = (By.XPATH, f"//div[contains(@class, 'inventory_item')]//div[@class='inventory_item_name' and normalize-space(text())='{name}']/../following-sibling::div//button[not(starts-with(@id,'remove'))]")
            self.click(btn)
        # Wait until item reflects added state
        self.wait_until_item_added(name)

    def open_cart(self):
        self.click(self.CART_LINK)

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE)

    def sort_by(self, value: str):
        from selenium.webdriver.support.ui import Select
        select = Select(self.driver.find_element(*self.SORT_DROPDOWN))
        select.select_by_value(value)  # e.g., az|za|lohi|hilo
        
    def get_cart_badge_number(self) -> int:
        """Get the number in the cart badge."""
        try:
            self.wait_short.until(EC.presence_of_element_located(self.CART_BADGE))
            badge = self.driver.find_element(*self.CART_BADGE)
            return int(badge.text)
        except:
            return 0

    def get_item_names(self):
        """Return a list of visible inventory item names in current order."""
        items = self.find_elements(self.ITEM)
        return [it.find_element(*self.ITEM_NAME).text for it in items]

    def get_item_prices(self):
        """Return a list of item prices as floats in current order."""
        items = self.find_elements(self.ITEM)
        prices = []
        for it in items:
            raw = it.find_element(*self.ITEM_PRICE).text  # like $29.99
            try:
                prices.append(float(raw.replace("$", "").strip()))
            except Exception:
                prices.append(0.0)
        return prices

    def get_first_item_name(self) -> str:
        names = self.get_item_names()
        return names[0] if names else ""

    def is_item_added(self, name: str) -> bool:
        """Check if the given item shows 'Remove' button (added state)."""
        remove_btn = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item')]" \
            f"[.//div[contains(@class,'inventory_item_name')][normalize-space(text())='{name}']]" \
            f"//button[starts-with(@data-test,'remove-') or starts-with(@id,'remove-')]"
        )
        return self.is_visible(remove_btn)

    def wait_until_item_added(self, name: str):
        """Wait until item shows as added (Remove button visible)."""
        remove_btn = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item')]" \
            f"[.//div[contains(@class,'inventory_item_name')][normalize-space(text())='{name}']]" \
            f"//button[starts-with(@data-test,'remove-') or starts-with(@id,'remove-')]"
        )
        self.wait.until(EC.visibility_of_element_located(remove_btn))
