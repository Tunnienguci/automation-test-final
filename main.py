import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from utils.config import settings
import tempfile
import shutil


def create_driver(browser: str, headless: bool = False):
    """Create a Selenium WebDriver instance."""
    if browser == "chrome":
        options = ChromeOptions()
        # Use a fresh temporary user data dir to avoid any existing browser profile prompts
        temp_profile_dir = tempfile.mkdtemp(prefix="selenium-chrome-profile-")
        options.add_argument(f"--user-data-dir={temp_profile_dir}")
        options.add_argument("--no-first-run")
        options.add_argument("--no-default-browser-check")
        options.add_argument("--disable-sync")
        options.add_argument("--disable-extensions")
        if headless:
            options.add_argument("--headless=new")
        
        # Disable password manager and autofill
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2,
            "autofill.profile_enabled": False,
            "autofill.credit_card_enabled": False,
            "password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        
        # Disable Chrome automation info bars and popups
        options.add_experimental_option("excludeSwitches", ["enable-automation"]) 
        options.add_experimental_option("useAutomationExtension", False)
        # Disable password related features/popups at feature-flag level
        options.add_argument("--disable-features=PasswordLeakDetection,PasswordManagerOnboarding,PasswordManagerEnableAccountStorage,AutofillServerCommunication")
        # Misc hardening
        options.add_argument("--disable-notifications")
        
        options.add_argument("--window-size=1440,900")
        
        service = ChromeService(executable_path=ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        # Execute CDP command to disable password manager
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {get: () => undefined})
                if (window.chrome) {
                    window.chrome.runtime = {}
                }
                // Disable Credential Management API prompts
                if ('credentials' in navigator) {
                  try { navigator.credentials.preventSilentAccess && navigator.credentials.preventSilentAccess(); } catch(e) {}
                }
            """
        })
        
    elif browser in ("edge", "msedge"):
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        # Disable Edge password manager
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        })
        # Use a fresh temporary user data dir to avoid any existing browser profile prompts
        temp_profile_dir = tempfile.mkdtemp(prefix="selenium-edge-profile-")
        options.add_argument(f"--user-data-dir={temp_profile_dir}")
        options.add_argument("--no-first-run")
        options.add_argument("--no-default-browser-check")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-sync")
        options.add_argument("--disable-features=PasswordLeakDetection,PasswordManagerOnboarding,PasswordManagerEnableAccountStorage,AutofillServerCommunication")
        options.add_argument("--disable-notifications")
        options.add_argument("--window-size=1440,900")
        service = EdgeService(executable_path=EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.set_page_load_timeout(settings.page_load_timeout)
    driver.implicitly_wait(settings.implicit_wait)
    return driver


def main():
    browser = settings.browser
    headless = settings.headless
    driver = create_driver(browser, headless=headless)
    try:
        pytest.main([
            "-q",
            "--maxfail=1",
            "--disable-warnings",
            "--html=reports/report.html",
            "--self-contained-html",
            "--browser", browser,
            "tests"
        ])
    finally:
        driver.quit()


if __name__ == "__main__":
    main()