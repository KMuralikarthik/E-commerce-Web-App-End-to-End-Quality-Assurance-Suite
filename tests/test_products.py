import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestProducts:

    def login(self, driver):
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        return ProductsPage(driver)

    def test_products_page_title(self, driver):
        """TC009 - Products page title should be 'Products'."""
        page = self.login(driver)
        assert page.get_page_title() == "Products"

    def test_products_count(self, driver):
        """TC010 - SauceDemo should display exactly 6 products."""
        page = self.login(driver)
        assert page.get_product_count() == 6, f"Expected 6 products, got {page.get_product_count()}"

    def test_sort_name_a_to_z(self, driver):
        """TC011 - Sort A→Z should return names in ascending alphabetical order."""
        page = self.login(driver)
        page.sort_by("az")
        names = page.get_all_product_names()
        assert names == sorted(names), "Products not sorted A→Z"

    def test_sort_name_z_to_a(self, driver):
        """TC012 - Sort Z→A should return names in descending alphabetical order."""
        page = self.login(driver)
        page.sort_by("za")
        names = page.get_all_product_names()
        assert names == sorted(names, reverse=True), "Products not sorted Z→A"

    def test_sort_price_low_to_high(self, driver):
        """TC013 - Sort price low→high should return prices in ascending order."""
        page = self.login(driver)
        page.sort_by("lohi")
        prices = page.get_all_product_prices()
        assert prices == sorted(prices), "Prices not sorted low→high"

    def test_sort_price_high_to_low(self, driver):
        """TC014 - Sort price high→low should return prices in descending order."""
        page = self.login(driver)
        page.sort_by("hilo")
        prices = page.get_all_product_prices()
        assert prices == sorted(prices, reverse=True), "Prices not sorted high→low"

    def test_product_detail_page(self, driver):
        """TC015 - Clicking a product should open its detail page."""
        page = self.login(driver)
        names = page.get_all_product_names()
        first_product = names[0]
        page.click_product(first_product)
        assert "inventory-item" in driver.current_url or "id=" in driver.current_url, \
            "Should navigate to product detail page"

    def test_all_products_have_prices(self, driver):
        """TC016 - Every product should have a price displayed."""
        page = self.login(driver)
        prices = page.get_all_product_prices()
        assert len(prices) == 6, "All 6 products should have prices"
        for price in prices:
            assert price > 0, f"Price should be positive, got {price}"
