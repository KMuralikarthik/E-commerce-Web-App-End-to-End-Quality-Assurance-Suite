from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductsPage(BasePage):

    # Locators
    PAGE_TITLE       = (By.CLASS_NAME, "title")
    PRODUCT_NAMES    = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES   = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_ITEMS    = (By.CLASS_NAME, "inventory_item")
    SORT_DROPDOWN    = (By.CLASS_NAME, "product_sort_container")
    BURGER_MENU      = (By.ID, "react-burger-menu-btn")
    SIDEBAR_LOGOUT   = (By.ID, "logout_sidebar_link")
    SIDEBAR_ALLITEMS = (By.ID, "inventory_sidebar_link")
    SIDEBAR_ABOUT    = (By.ID, "about_sidebar_link")

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def get_all_product_names(self):
        return [el.text for el in self.find_elements(self.PRODUCT_NAMES)]

    def get_all_product_prices(self):
        raw = [el.text for el in self.find_elements(self.PRODUCT_PRICES)]
        return [float(p.replace("$", "")) for p in raw]

    def get_product_count(self):
        return len(self.driver.find_elements(*self.PRODUCT_ITEMS))

    def sort_by(self, option_value):
        """option_value: 'az', 'za', 'lohi', 'hilo'"""
        Select(self.driver.find_element(*self.SORT_DROPDOWN)).select_by_value(option_value)

    def open_burger_menu(self):
        self.click(self.BURGER_MENU)
        # Wait for menu to slide open
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.by import By
        self.wait.until(EC.visibility_of_element_located(self.SIDEBAR_LOGOUT))

    def logout(self):
        self.open_burger_menu()
        self.click(self.SIDEBAR_LOGOUT)
        self.wait_for_url_contains("saucedemo.com")

    def click_product(self, name):
        """Click a product by its exact name."""
        products = self.find_elements(self.PRODUCT_NAMES)
        for p in products:
            if p.text == name:
                p.click()
                return
        raise ValueError(f"Product '{name}' not found on page")
