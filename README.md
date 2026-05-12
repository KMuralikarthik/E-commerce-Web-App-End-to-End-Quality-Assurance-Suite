# E-Commerce Web App — End-to-End QA Suite

**Website Under Test:** [SauceDemo](https://www.saucedemo.com)  
**Tools:** Python, Selenium, PyTest, Postman, Jira/Excel, GitHub, VS Code, Chrome  
**Skills Gained:** Manual Testing, Automation Testing, API Testing, Bug Tracking, QA Reporting

---

## Project Structure

```
Ecommerce-QA-Suite/
├── tests/          → Automated test scripts
├── pages/          → Page Object Model classes
├── screenshots/    → Captured screenshots
├── reports/        → HTML test reports
├── testdata/       → Test data files
└── README.md       → This file
```

---

## Phase 1 — Understand the Website

1. Open https://www.saucedemo.com
2. Explore all features manually:
   - Login with valid/invalid credentials
   - Browse products
   - Add/remove items from cart
   - Complete checkout flow
   - Logout

**Goal:** Know what the app does before testing it.

---

## Phase 2 — Write Test Cases

Create an Excel file `Test_Cases.xlsx` with this format:

| Test ID | Module   | Scenario              | Steps                          | Expected Result     | Actual Result | Status |
|---------|----------|-----------------------|--------------------------------|---------------------|---------------|--------|
| TC001   | Login    | Valid login           | Enter valid user/pass, click login | Redirected to products page | - | - |
| TC002   | Login    | Invalid password      | Enter wrong password           | Error message shown | - | - |
| TC003   | Login    | Empty fields          | Click login without input      | Validation error    | - | - |
| TC004   | Cart     | Add product           | Click "Add to Cart"            | Cart count increases | - | - |
| TC005   | Cart     | Remove product        | Click "Remove"                 | Cart count decreases | - | - |
| TC006   | Checkout | Complete order        | Fill details, click finish     | Order confirmation shown | - | - |
| TC007   | Logout   | Logout session        | Click menu > Logout            | Redirected to login | - | - |

**Cover:** Login, Products, Cart, Checkout, Logout — both positive and negative scenarios.

---

## Phase 3 — Manual Testing

Execute each test case from your Excel sheet manually in Chrome.

**Testing types to perform:**

| Type               | What to Check                          |
|--------------------|----------------------------------------|
| Functional Testing | Does each feature work as expected?    |
| UI Testing         | Is layout/design correct?              |
| Smoke Testing      | Does the app load and run basically?   |
| Regression Testing | Do old features break after changes?   |

Fill in **Actual Result** and **Status (Pass/Fail)** columns in your Excel sheet.

---

## Phase 4 — Bug Reporting

Create a `Bug_Report.xlsx` or log bugs in Jira.

**Bug format:**

| Bug ID | Title                   | Severity | Priority | Steps to Reproduce        | Expected          | Actual             | Screenshot |
|--------|-------------------------|----------|----------|---------------------------|-------------------|--------------------|------------|
| BUG001 | Cart count not updating | High     | High     | Add item, check cart icon | Count shows 1     | Count shows 0      | attach.png |
| BUG002 | Checkout button broken  | Critical | High     | Add item, go to checkout  | Proceeds to form  | Nothing happens    | attach.png |

**Severity levels:** Critical → High → Medium → Low

---

## Phase 5 — Automation Testing

### Setup

```bash
pip install selenium pytest pytest-html webdriver-manager
```

### Folder setup

```bash
mkdir Ecommerce-QA-Suite
cd Ecommerce-QA-Suite
mkdir tests pages screenshots reports testdata
```

### pages/login_page.py — Page Object

```python
from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_button   = (By.ID, "login-button")
        self.error_message  = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get("https://www.saucedemo.com")

    def login(self, username, password):
        self.driver.find_element(*self.username_field).clear()
        self.driver.find_element(*self.username_field).send_keys(username)
        self.driver.find_element(*self.password_field).clear()
        self.driver.find_element(*self.password_field).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def get_error(self):
        return self.driver.find_element(*self.error_message).text
```

### pages/cart_page.py — Cart Page Object

```python
from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.add_button    = (By.CSS_SELECTOR, ".btn_inventory")
        self.cart_icon     = (By.CLASS_NAME, "shopping_cart_badge")
        self.remove_button = (By.CSS_SELECTOR, ".btn_secondary")

    def add_first_item(self):
        self.driver.find_element(*self.add_button).click()

    def get_cart_count(self):
        return self.driver.find_element(*self.cart_icon).text

    def remove_first_item(self):
        self.driver.find_element(*self.remove_button).click()
```

### tests/conftest.py — Shared Browser Setup

```python
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()
```

### tests/test_login.py — Login Tests

```python
import pytest
from pages.login_page import LoginPage

class TestLogin:

    def test_valid_login(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "secret_sauce")
        assert "inventory" in driver.current_url, "Login failed — not on products page"

    def test_invalid_password(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("standard_user", "wrong_password")
        error = page.get_error()
        assert "Username and password do not match" in error

    def test_empty_fields(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("", "")
        error = page.get_error()
        assert "Username is required" in error
```

### tests/test_cart.py — Cart Tests

```python
import pytest
from pages.login_page import LoginPage
from pages.cart_page import CartPage

class TestCart:

    def test_add_to_cart(self, driver):
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        cart = CartPage(driver)
        cart.add_first_item()
        assert cart.get_cart_count() == "1", "Cart count should be 1 after adding item"

    def test_remove_from_cart(self, driver):
        LoginPage(driver).open()
        LoginPage(driver).login("standard_user", "secret_sauce")
        cart = CartPage(driver)
        cart.add_first_item()
        cart.remove_first_item()
        badges = driver.find_elements("class name", "shopping_cart_badge")
        assert len(badges) == 0, "Cart should be empty after removing item"
```

### Run Tests & Generate Report

```bash
pytest tests/ --html=reports/report.html --self-contained-html -v
```

Open `reports/report.html` in Chrome to view pass/fail results.

---

## Phase 6 — API Testing (Postman)

SauceDemo is a frontend-only demo, so use a real REST API for practice.

**Recommended free API:** https://reqres.in

### Steps

1. Open Postman
2. Create a new Collection: `Ecommerce API Tests`
3. Add these requests:

| Request       | Method | URL                           | Expected Status |
|---------------|--------|-------------------------------|-----------------|
| Login         | POST   | https://reqres.in/api/login   | 200 OK          |
| Get Users     | GET    | https://reqres.in/api/users   | 200 OK          |
| Create User   | POST   | https://reqres.in/api/users   | 201 Created     |
| Invalid Login | POST   | https://reqres.in/api/login   | 400 Bad Request |

### Login POST body (JSON)

```json
{
  "email": "eve.holt@reqres.in",
  "password": "cityslicka"
}
```

### Postman Tests tab (add to each request)

```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response time under 2s", function () {
    pm.expect(pm.response.responseTime).to.be.below(2000);
});

pm.test("Token exists in response", function () {
    var json = pm.response.json();
    pm.expect(json.token).to.exist;
});
```

4. Click **Run Collection** to execute all API tests
5. Export results as `API_Test_Results.json`

---

## Phase 7 — Final QA Report

Create `Final_QA_Report.xlsx` with this summary:

| Metric              | Count |
|---------------------|-------|
| Total Test Cases    | 20    |
| Passed              | 17    |
| Failed              | 3     |
| Bugs Found          | 4     |
| Critical Bugs       | 1     |
| High Severity Bugs  | 2     |
| Automated Tests     | 5     |
| API Tests           | 4     |

**Include:**
- Test execution summary
- Bug list with severity
- Screenshots of failures
- Automation report (HTML from pytest)
- API test results (from Postman)

---

## SauceDemo Login Credentials

| Username                | Password     | Notes               |
|-------------------------|--------------|---------------------|
| standard_user           | secret_sauce | Normal user         |
| locked_out_user         | secret_sauce | Tests locked state  |
| problem_user            | secret_sauce | Tests UI bugs       |
| performance_glitch_user | secret_sauce | Tests slow load     |

---

## Interview Answers (Quick Reference)

**Q: How did you start the project?**  
I analyzed the application modules and understood all major functionalities before creating test scenarios.

**Q: How did you write test cases?**  
I created test cases covering positive and negative workflows for login, cart, and checkout with clear steps, expected and actual results.

**Q: How did you report bugs?**  
I documented defects with severity, priority, reproduction steps, and screenshots using structured bug reports in Excel/Jira.

**Q: What did you automate?**  
I automated login and cart operations using Selenium WebDriver and PyTest with the Page Object Model design pattern.

**Q: Did you do API testing?**  
Yes, I validated REST APIs using Postman by checking status codes, response data, and response time.

---

*Push to GitHub with a clear commit history showing each phase.*
