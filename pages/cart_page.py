from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    # Locators
    BTN_ADD_FIRST    = (By.CSS_SELECTOR, ".btn_inventory")
    CART_BADGE       = (By.CLASS_NAME, "shopping_cart_badge")
    BTN_REMOVE_FIRST = (By.CSS_SELECTOR, ".btn_secondary")
    CART_LINK        = (By.CLASS_NAME, "shopping_cart_link")
    CART_ITEMS       = (By.CLASS_NAME, "cart_item")

    def add_first_item(self):
        self.click(self.BTN_ADD_FIRST)

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return badges[0].text if badges else "0"

    def remove_first_item(self):
        self.click(self.BTN_REMOVE_FIRST)

    def is_cart_empty(self):
        return len(self.driver.find_elements(*self.CART_BADGE)) == 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url_contains("cart")

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEMS)
