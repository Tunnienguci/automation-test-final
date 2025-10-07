import pytest
from main import create_driver
from utils.config import settings


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture(scope="session")
def base_url():
    return settings.base_url


@pytest.fixture(scope="session")
def features():
    return settings.features


@pytest.fixture()
def driver(request):
    browser = request.config.getoption("--browser")
    headless = settings.headless
    drv = create_driver(browser, headless=headless)
    yield drv
    drv.quit()


@pytest.fixture()
def login(driver, base_url):
    """Login fixture with standard user."""
    from pages.login_page import LoginPage
    login_page = LoginPage(driver)
    login_page.open_login(base_url)
    login_page.login("standard_user", "secret_sauce")
    return driver


@pytest.fixture(autouse=True)
def _sync_after_test(driver):
    """Ensure page is idle after each test without hard sleeps."""
    yield
    try:
        driver.execute_script("return document.readyState")
    except Exception:
        pass
