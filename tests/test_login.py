import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestLogin:

    def test_valid_login(self, driver):
        """TC001 - Valid credentials should land on products page."""
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "secret_sauce")
        assert page.is_on_products_page(), "Expected inventory page after valid login"

    def test_invalid_password(self, driver):
        """TC002 - Wrong password should show error message."""
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "wrong_password")
        assert "Username and password do not match" in page.get_error_message()

    def test_empty_username(self, driver):
        """TC003 - Empty username should show validation error."""
        page = LoginPage(driver)
        page.open()
        page.login("", "secret_sauce")
        assert "Username is required" in page.get_error_message()

    def test_empty_password(self, driver):
        """TC004 - Empty password should show validation error."""
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "")
        assert "Password is required" in page.get_error_message()

    def test_empty_both_fields(self, driver):
        """TC005 - Both fields empty should show username required error."""
        page = LoginPage(driver)
        page.open()
        page.login("", "")
        assert "Username is required" in page.get_error_message()

    def test_locked_out_user(self, driver):
        """TC006 - Locked user should see locked out error."""
        page = LoginPage(driver)
        page.open()
        page.login("locked_out_user", "secret_sauce")
        assert "locked out" in page.get_error_message().lower()

    def test_logout(self, driver):
        """TC007 - After login, logout should return to login page."""
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        products = ProductsPage(driver)
        products.logout()
        assert driver.current_url.rstrip("/") == LoginPage.URL

    def test_problem_user_login(self, driver):
        """TC008 - Problem user should still be able to login."""
        page = LoginPage(driver)
        page.open()
        page.login("problem_user", "secret_sauce")
        assert page.is_on_products_page(), "Problem user should reach inventory page"
