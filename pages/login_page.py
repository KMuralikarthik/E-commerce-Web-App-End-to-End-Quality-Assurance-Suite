from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"

    # Locators
    USERNAME   = (By.ID, "user-name")
    PASSWORD   = (By.ID, "password")
    BTN_LOGIN  = (By.ID, "login-button")
    ERROR_MSG  = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.BTN_LOGIN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def is_on_products_page(self):
        self.wait_for_url_contains("inventory")
        return "inventory" in self.driver.current_url
