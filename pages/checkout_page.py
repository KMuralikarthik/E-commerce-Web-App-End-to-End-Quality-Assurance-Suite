from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    # Locators
    BTN_CHECKOUT  = (By.ID, "checkout")
    FIRST_NAME    = (By.ID, "first-name")
    LAST_NAME     = (By.ID, "last-name")
    POSTAL_CODE   = (By.ID, "postal-code")
    BTN_CONTINUE  = (By.ID, "continue")
    BTN_FINISH    = (By.ID, "finish")
    ERROR_MSG     = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HDR  = (By.CLASS_NAME, "complete-header")

    def click_checkout(self):
        self.click(self.BTN_CHECKOUT)

    def fill_info(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def click_continue(self):
        self.click(self.BTN_CONTINUE)

    def click_finish(self):
        self.click(self.BTN_FINISH)

    def is_order_complete(self):
        self.wait_for_url_contains("checkout-complete")
        return "checkout-complete" in self.driver.current_url

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HDR)
