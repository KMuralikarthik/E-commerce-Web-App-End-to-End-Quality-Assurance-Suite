import pytest
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.products_page import ProductsPage


class TestCart:

    def login(self, driver):
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")

    def test_add_to_cart(self, driver):
        """TC017 - Adding an item should increase cart count to 1."""
        self.login(driver)
        cart = CartPage(driver)
        cart.add_first_item()
        assert cart.get_cart_count() == "1", "Cart count should be 1 after adding one item"

    def test_remove_from_cart(self, driver):
        """TC018 - Removing an item should empty the cart."""
        self.login(driver)
        cart = CartPage(driver)
        cart.add_first_item()
        cart.remove_first_item()
        assert cart.is_cart_empty(), "Cart should be empty after removing the item"

    def test_cart_persists_after_navigation(self, driver):
        """TC019 - Cart count should persist when navigating away and back."""
        self.login(driver)
        cart = CartPage(driver)
        cart.add_first_item()
        count_before = cart.get_cart_count()
        products = ProductsPage(driver)
        products.open_burger_menu()
        products.click(products.SIDEBAR_ALLITEMS)
        count_after = cart.get_cart_count()
        assert count_before == count_after, "Cart count should persist after navigation"

    def test_cart_page_shows_added_item(self, driver):
        """TC020 - Cart page should list the item that was added."""
        self.login(driver)
        cart = CartPage(driver)
        cart.add_first_item()
        cart.go_to_cart()
        items = cart.get_cart_items()
        assert len(items) == 1, "Cart page should show exactly 1 item"

    def test_add_multiple_items(self, driver):
        """TC021 - Adding two items should show cart count of 2."""
        self.login(driver)
        products = ProductsPage(driver)
        all_btns = driver.find_elements("css selector", ".btn_inventory")
        all_btns[0].click()
        all_btns[1].click()
        cart = CartPage(driver)
        assert cart.get_cart_count() == "2", "Cart count should be 2 after adding two items"

    def test_cart_item_has_name_and_price(self, driver):
        """TC022 - Cart item should display name and price."""
        self.login(driver)
        cart = CartPage(driver)
        cart.add_first_item()
        cart.go_to_cart()
        item = cart.get_cart_items()[0]
        name  = item.find_element("class name", "inventory_item_name").text
        price = item.find_element("class name", "inventory_item_price").text
        assert len(name) > 0,  "Cart item should have a name"
        assert "$" in price,   "Cart item price should contain $"
