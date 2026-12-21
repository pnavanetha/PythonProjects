
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from utilities.test_data_reader import TestDataReader
from utilities.read_config import ReadConfig


@pytest.fixture(scope="module")
def authenticated_driver():

    config = ReadConfig()
    login_data = TestDataReader.read_login_data()

    options = webdriver.ChromeOptions()

    # Handle SSL certificate warning
    options.accept_insecure_certs = True

    # Keep browser open after test execution
    options.add_experimental_option("detach", True)

    # Launch Chrome
    driver = webdriver.Chrome(options=options)

    driver.maximize_window()

    wait = WebDriverWait(driver, 30)

    # Open application
    base_url = config.get(
        "APPLICATION",
        "base_url"
    )

    driver.get(base_url)

    # Login using valid credentials
    login_page = LoginPage(driver)

    data = login_data["valid_login"]

    login_page.login(
        data["username"],
        data["password"]
    )

    # Wait for successful login
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "menu-toggle")
        )
    )

    print("\n================================")
    print("Login successful")
    print("Dashboard loaded successfully")
    print("Master Data menu available")
    print("================================\n")

    yield driver

    # Do not close browser automatically
    print("\nTest execution completed.")
    print("Chrome browser remains open.")
