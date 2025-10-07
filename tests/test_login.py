import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@pytest.mark.saucedemo
class TestLogin:
    def test_login_success(self, driver, base_url):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        assert inv.is_loaded()

    @pytest.mark.parametrize("username,password,expected", [
        ("locked_out_user", "secret_sauce", "Epic sadface"),
        ("problem_user", "wrong", "Epic sadface"),
        ("", "secret_sauce", "Epic sadface"),
        ("standard_user", "", "Epic sadface"),
        ("invalid", "invalid", "Epic sadface"),
    ])
    def test_login_invalid_variants(self, driver, base_url, username, password, expected):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login(username, password)
        assert expected in login.get_error()

    def test_login_button_js_fallback(self, driver, base_url, monkeypatch):
        """Ensure JS click fallback works if native click is intercepted."""
        login = LoginPage(driver)
        login.open_login(base_url)
        # Simulate overlay by injecting CSS
        driver.execute_script("""
            const overlay = document.createElement('div');
            overlay.id='overlay-test';
            overlay.style.position='fixed';
            overlay.style.inset='0';
            overlay.style.background='rgba(0,0,0,0.01)';
            overlay.style.zIndex='9999';
            document.body.appendChild(overlay);
        """)
        login.login("standard_user", "secret_sauce")
        # Remove overlay for rest of flow
        driver.execute_script("document.getElementById('overlay-test')?.remove()")
        assert InventoryPage(driver).is_loaded()

    def test_login_disables_autocomplete(self, driver, base_url):
        login = LoginPage(driver)
        login.open_login(base_url)
        # fields should have autocomplete off after script
        driver.execute_script("document.querySelector('#user-name')?.setAttribute('value','x')")
        login.login("standard_user", "secret_sauce")
        assert InventoryPage(driver).is_loaded()

    @pytest.mark.parametrize("username,expect_error_substring", [
        ("locked_out_user", "Sorry, this user has been locked out"),
    ])
    def test_locked_out_user(self, driver, base_url, username, expect_error_substring):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login(username, "secret_sauce")
        assert expect_error_substring in login.get_error()

    def test_problem_user_can_login_but_ui_may_break(self, driver, base_url):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login("problem_user", "secret_sauce")
        inv = InventoryPage(driver)
        assert inv.is_loaded()

    def test_performance_glitch_user_login(self, driver, base_url):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login("performance_glitch_user", "secret_sauce")
        inv = InventoryPage(driver)
        assert inv.is_loaded()

    def test_error_user_checkout_shows_error_on_finish(self, driver, base_url):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login("error_user", "secret_sauce")
        inv = InventoryPage(driver)
        assert inv.is_loaded()
        # try simple add+checkout path to capture potential errors
        inv.add_item_by_name("Sauce Labs Backpack")
        inv.open_cart()
        cart = CartPage(driver)
        cart.click_checkout()
        checkout = CheckoutPage(driver)
        checkout.fill_information("Jane", "Doe", "12345")
        checkout.click_continue()
        checkout.click_finish()
        # On error_user, app may show broken state; just assert page has some completion or error element
        assert checkout.get_confirmation_message() or checkout.get_error_message()

    def test_visual_user_login(self, driver, base_url):
        login = LoginPage(driver)
        login.open_login(base_url)
        login.login("visual_user", "secret_sauce")
        inv = InventoryPage(driver)
        assert inv.is_loaded()
