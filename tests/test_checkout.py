import pytest
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:

    def setup_with_item(self, driver):
        """Login, add one item, go to cart."""
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        CartPage(driver).add_first_item()
        CartPage(driver).go_to_cart()

    def test_complete_checkout(self, driver):
        """TC023 - Full checkout flow should reach order complete page."""
        self.setup_with_item(driver)
        checkout = CheckoutPage(driver)
        checkout.click_checkout()
        checkout.fill_info("John", "Doe", "12345")
        checkout.click_continue()
        checkout.click_finish()
        assert checkout.is_order_complete(), "Expected checkout-complete page"

    def test_complete_header_text(self, driver):
        """TC024 - Order complete header should say 'Thank you for your order!'"""
        self.setup_with_item(driver)
        checkout = CheckoutPage(driver)
        checkout.click_checkout()
        checkout.fill_info("Jane", "Smith", "67890")
        checkout.click_continue()
        checkout.click_finish()
        assert "Thank you" in checkout.get_complete_header()

    def test_checkout_without_info(self, driver):
        """TC025 - Clicking continue without filling info should show error."""
        self.setup_with_item(driver)
        checkout = CheckoutPage(driver)
        checkout.click_checkout()
        checkout.click_continue()
        assert "First Name is required" in checkout.get_error_message()

    def test_checkout_missing_last_name(self, driver):
        """TC026 - Missing last name should show error."""
        self.setup_with_item(driver)
        checkout = CheckoutPage(driver)
        checkout.click_checkout()
        checkout.fill_info("John", "", "12345")
        checkout.click_continue()
        assert "Last Name is required" in checkout.get_error_message()

    def test_checkout_missing_postal_code(self, driver):
        """TC027 - Missing postal code should show error."""
        self.setup_with_item(driver)
        checkout = CheckoutPage(driver)
        checkout.click_checkout()
        checkout.fill_info("John", "Doe", "")
        checkout.click_continue()
        assert "Postal Code is required" in checkout.get_error_message()

    def test_checkout_empty_cart(self, driver):
        """TC028 - Cart page with no items should show zero cart items."""
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        CartPage(driver).go_to_cart()
        items = CartPage(driver).get_cart_items()
        assert len(items) == 0, "Cart should be empty"
