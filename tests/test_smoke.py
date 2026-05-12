"""
Smoke Test Suite — quick sanity check that the app is alive.
Run these first before the full suite.
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestSmoke:

    def test_site_loads(self, driver):
        """SMOKE01 - SauceDemo homepage should load."""
        driver.get("https://www.saucedemo.com")
        assert "Swag Labs" in driver.title, f"Unexpected title: {driver.title}"

    def test_login_works(self, driver):
        """SMOKE02 - Standard user can login."""
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "secret_sauce")
        assert page.is_on_products_page()

    def test_products_visible(self, driver):
        """SMOKE03 - At least one product is visible after login."""
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        page = ProductsPage(driver)
        assert page.get_product_count() > 0, "No products visible"

    def test_add_to_cart_works(self, driver):
        """SMOKE04 - Can add item to cart."""
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        cart = CartPage(driver)
        cart.add_first_item()
        assert cart.get_cart_count() == "1"

    def test_checkout_page_reachable(self, driver):
        """SMOKE05 - Checkout page is reachable from cart."""
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        CartPage(driver).add_first_item()
        CartPage(driver).go_to_cart()
        CheckoutPage(driver).click_checkout()
        assert "checkout-step-one" in driver.current_url
