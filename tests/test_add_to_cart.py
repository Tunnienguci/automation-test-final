import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

class TestAddToCart:
    @pytest.mark.parametrize("item_name", [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ])
    def test_add_single_item_to_cart(self, login, item_name):
        """Add item and assert Remove state + cart contains item (SauceDemo)."""
        inv = InventoryPage(login)
        inv.add_item_by_name(item_name)
        assert inv.is_item_added(item_name)
        inv.open_cart()
        cart = CartPage(login)
        assert cart.item_exists(item_name), f"Item {item_name} not found in cart"

    def test_add_multiple_items(self, login):
        """Test adding multiple items to cart."""
        items = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        inv = InventoryPage(login)
        for item in items:
            inv.add_item_by_name(item)
            assert inv.is_item_added(item)
        inv.open_cart()
        cart = CartPage(login)
        for item in items:
            assert cart.item_exists(item), f"Item {item} not found in cart"

    def test_add_remove_items(self, login):
        """Test adding and removing items from cart."""
        inv = InventoryPage(login)
        item = "Sauce Labs Backpack"
        inv.add_item_by_name(item)
        inv.open_cart()
        cart = CartPage(login)
        assert cart.item_exists(item)
        cart.remove_item(item)
        assert not cart.item_exists(item)

    def test_cart_quantity(self, login):
        """Test cart badge quantity updates correctly."""
        inv = InventoryPage(login)
        items = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        for item in items:
            inv.add_item_by_name(item)
        assert inv.get_cart_badge_number() == len(items)

    def test_cart_list_item_names(self, login):
        inv = InventoryPage(login)
        inv.add_item_by_name("Sauce Labs Backpack")
        inv.add_item_by_name("Sauce Labs Bike Light")
        inv.open_cart()
        cart = CartPage(login)
        names = cart.get_item_names()
        assert "Sauce Labs Backpack" in names and "Sauce Labs Bike Light" in names

    def test_open_cart_from_inventory(self, login):
        inv = InventoryPage(login)
        inv.open_cart()
        cart = CartPage(login)
        assert cart.get_item_count() >= 0
