from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.data_reader import get_login_data
from utils.logger import logger
from selenium.webdriver.support.ui import WebDriverWait

###-----------------------------TEST CASE- 1 -----------------------------------------------------

def test_login_multiple_data(driver):
    # ===== Step 0: Start logging =====
    logger.info("===== Starting TC1: Login with multiple credentials =====")

    # ===== Step 1: Read test data from Excel =====
    testdata = get_login_data("testdata/login.xlsx", "Sheet1")

    # ===== Step 2: Create Page Object instances =====
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    # ===== Step 3: Loop through each username & password =====
    for data in testdata:
        username = data[0]
        password = data[1]

        logger.info(f"Testing with Username: {username} | Password: {password}")

        # ===== Step 4: Enter login details =====
        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()

        # ===== Step 5: Wait for result (IMPORTANT) =====
        wait = WebDriverWait(driver, 10)

        # Wait until either dashboard OR login page appears
        wait.until(lambda d: "dashboard" in d.current_url or "auth/login" in d.current_url)
##              ADD THIS WAIT (IMPORTANT FIX)
        wait = WebDriverWait(driver, 10)
        wait.until(lambda d: "dashboard" in d.current_url or "auth/login" in d.current_url)

        # ===== Step 6: Capture current URL =====
        current_url = driver.current_url.lower()
        print("Current URL:", current_url)  # Debug purpose

        # ===== Step 7: Validate login result =====
        if "dashboard" in current_url:
            # Valid Login Case
            logger.info("Valid login → Dashboard loaded successfully")

            # Assertion to confirm dashboard
            assert "dashboard" in current_url, "Dashboard  not loaded after valid login"

            # Logout to prepare for next iteration
            dashboard_page.logout()

        else:
            #  Invalid Login Case
            logger.info("Invalid login → Stayed on login page")

            # Assertion to confirm still on login page
            assert "auth/login" in current_url

    # Test function for validating login fields

###-----------------------------TEST CASE- 3 -----------------------------------------------------

def test_login_fields_visibility(driver):
    # Log start of test case
    logger.info("===== Starting TC3: Validate Login Fields =====")

    # Step 1: Open application URL
    driver.get("https://opensource-demo.orangehrmlive.com")

    # Step 2: Create LoginPage object
    login_page = LoginPage(driver)

    # Step 3: Check username field visibility
    # Assert ensures test fails if condition is False
    assert login_page.is_username_visible(), "Username field not visible"

    # Step 4: Check username field is enabled (can type)
    assert login_page.is_username_enabled(), "Username field not enabled"

    # Step 5: Check password field visibility
    assert login_page.is_password_visible(), "Password field not visible"

    # Step 6: Check password field is enabled
    assert login_page.is_password_enabled(), "Password field not enabled"

    # Log success message
    logger.info("Login fields are visible and enabled")

