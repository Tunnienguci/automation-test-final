import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:
    @pytest.fixture
    def cart_with_items(self, login):
        """Setup fixture to add items to cart before checkout."""
        inv = InventoryPage(login)
        inv.add_item_by_name("Sauce Labs Backpack")
        inv.open_cart()
        return login

    def test_checkout_happy_path(self, cart_with_items):
        """Test successful checkout with valid information."""
        cart = CartPage(cart_with_items)
        checkout = CheckoutPage(cart_with_items)
        
        # Proceed to checkout
        cart.click_checkout()
        
        # Fill checkout information
        checkout.fill_information("John", "Doe", "12345")
        checkout.click_continue()
        checkout.click_finish()
        
        # Verify success message
        assert checkout.get_confirmation_message() == "Thank you for your order!"

    @pytest.mark.parametrize("firstname,lastname,postal,expected_error", [
        ("", "Doe", "12345", "Error: First Name is required"),
        ("John", "", "12345", "Error: Last Name is required"),
        ("John", "Doe", "", "Error: Postal Code is required"),
        ("", "", "", "Error: First Name is required"),
    ])
    def test_checkout_validation(self, cart_with_items, firstname, lastname, postal, expected_error):
        """Test checkout form validation for missing fields."""
        cart = CartPage(cart_with_items)
        checkout = CheckoutPage(cart_with_items)
        
        cart.click_checkout()
        checkout.fill_information(firstname, lastname, postal)
        checkout.click_continue()
        
        assert checkout.get_error_message() == expected_error

    def test_checkout_special_characters(self, cart_with_items):
        """Test checkout with special characters in input fields."""
        cart = CartPage(cart_with_items)
        checkout = CheckoutPage(cart_with_items)
        
        cart.click_checkout()
        special_chars = "!@#$%^&*()"
        checkout.fill_information(special_chars, special_chars, special_chars)
        checkout.click_continue()
        
        # Verify order can still be completed with special characters
        checkout.click_finish()
        assert checkout.get_confirmation_message() == "Thank you for your order!"
        
    def test_checkout_with_multiple_items(self, login):
        """Test checkout with multiple items in cart."""
        inv = InventoryPage(login)
        items = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        
        # Add multiple items
        for item in items:
            inv.add_item_by_name(item)
            
        inv.open_cart()
        cart = CartPage(login)
        checkout = CheckoutPage(login)
        
        # Verify all items are in cart
        for item in items:
            assert cart.item_exists(item)
            
        # Complete checkout
        cart.click_checkout()
        checkout.fill_information("John", "Doe", "12345")
        checkout.click_continue()
        checkout.click_finish()
        
        assert checkout.get_confirmation_message() == "Thank you for your order!"

    def test_checkout_missing_all_fields(self, cart_with_items):
        cart = CartPage(cart_with_items)
        checkout = CheckoutPage(cart_with_items)
        cart.click_checkout()
        checkout.fill_information("", "", "")
        checkout.click_continue()
        assert "First Name is required" in checkout.get_error_message()

    def test_checkout_cancel_then_continue(self, cart_with_items):
        cart = CartPage(cart_with_items)
        checkout = CheckoutPage(cart_with_items)
        cart.click_checkout()
        # Simulate back navigation and continue
        checkout.driver.back()
        cart.click_checkout()
        checkout.fill_information("Jane", "Doe", "54321")
        checkout.click_continue()
        checkout.click_finish()
        assert checkout.get_confirmation_message() == "Thank you for your order!"
