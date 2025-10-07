from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "h3[data-test='error']")
    
    # Popup selectors
    CHANGE_PASSWORD_POPUP = (By.CSS_SELECTOR, "#change-password-modal")
    POPUP_CLOSE_BTN = (By.CSS_SELECTOR, "#change-password-modal .close-button")
    POPUP_REMIND_LATER = (By.CSS_SELECTOR, "#change-password-modal .remind-later-button")

    def open_login(self, base_url: str):
        self.open(base_url)
        self.suppress_browser_credential_prompts()
        self.handle_password_popup()

    def login(self, username: str, password: str):
        # Disable browser autocomplete to avoid password prompts
        self.driver.execute_script(
            "document.querySelector('#user-name')?.setAttribute('autocomplete','off');"
            "document.querySelector('#password')?.setAttribute('autocomplete','off');"
        )
        
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        
        # Prefer native click; fallback to JS if needed
        try:
            self.click(self.LOGIN_BTN)
        except Exception:
            login_btn = self.driver.find_element(*self.LOGIN_BTN)
            self.driver.execute_script("arguments[0].click();", login_btn)

    def suppress_browser_credential_prompts(self):
        """Best-effort JS side suppression for Credential Management UI."""
        try:
            self.driver.execute_script(
                """
                try {
                  if (navigator && navigator.credentials) {
                    navigator.credentials.preventSilentAccess && navigator.credentials.preventSilentAccess();
                  }
                  window.PasswordCredential = undefined;
                } catch(e) {}
                """
            )
        except Exception:
            pass

    def handle_password_popup(self):
        """Handle the change password popup if it appears."""
        try:
            # Wait for popup with a short timeout
            if self.wait_short.until(EC.visibility_of_element_located(self.CHANGE_PASSWORD_POPUP)):
                # Try close button first
                try:
                    self.wait_short.until(EC.element_to_be_clickable(self.POPUP_CLOSE_BTN)).click()
                    return
                except TimeoutException:
                    pass
                
                # Try "Remind me later" if close button doesn't work
                try:
                    self.wait_short.until(EC.element_to_be_clickable(self.POPUP_REMIND_LATER)).click()
                    return
                except TimeoutException:
                    pass
                
                # If both buttons fail, try ESC key
                from selenium.webdriver.common.keys import Keys
                self.driver.find_element(*self.CHANGE_PASSWORD_POPUP).send_keys(Keys.ESCAPE)
        except TimeoutException:
            # Popup didn't appear, continue normally
            pass

    def get_error(self):
        return self.get_text(self.ERROR) if self.is_visible(self.ERROR) else ""
