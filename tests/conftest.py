import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

SCREENSHOTS_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(__file__), "..", "reports"), exist_ok=True)


@pytest.fixture(scope="function")
def driver():
    """Launch Chrome before each test, quit after."""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])  # suppress DevTools noise
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Auto-screenshot on any UI test failure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            name = item.name.replace(" ", "_")
            path = os.path.join(SCREENSHOTS_DIR, f"FAIL_{name}.png")
            try:
                driver.save_screenshot(path)
                print(f"\n  [screenshot] {path}")
            except Exception:
                pass
