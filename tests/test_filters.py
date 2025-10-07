from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

class TestFilters:
    def test_sort_price_low_to_high(self, driver, base_url):
        LoginPage(driver).open_login(base_url)
        LoginPage(driver).login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        assert inv.is_loaded()
        inv.sort_by("lohi")  # low to high
        prices = inv.get_item_prices()
        assert prices == sorted(prices)

    def test_sort_price_high_to_low(self, driver, base_url):
        LoginPage(driver).open_login(base_url)
        LoginPage(driver).login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        inv.sort_by("hilo")
        prices = inv.get_item_prices()
        assert prices == sorted(prices, reverse=True)

    def test_sort_name_az(self, driver, base_url):
        LoginPage(driver).open_login(base_url)
        LoginPage(driver).login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        inv.sort_by("az")
        names = inv.get_item_names()
        assert names == sorted(names)

    def test_sort_name_za(self, driver, base_url):
        LoginPage(driver).open_login(base_url)
        LoginPage(driver).login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        inv.sort_by("za")
        names = inv.get_item_names()
        assert names == sorted(names, reverse=True)
