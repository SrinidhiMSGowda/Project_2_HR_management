# Import LoginPage (to open login page properly)
from pages.login_page import LoginPage

# Import ForgotPasswordPage
from pages.forgot_password_page import ForgotPasswordPage

# Import logger
from utils.logger import logger

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC


###-----------------------------TEST CASE- 7 -----------------------------------------------------
# Test case for Forgot Password functionality

def test_forgot_password(driver):
    # Log test start
    logger.info("===== Starting TC7: Forgot Password Test =====")

    # Open application URL
    driver.get("https://opensource-demo.orangehrmlive.com")

    # Wait for login page
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )

    # Create page objects
    login_page = LoginPage(driver)
    forgot_page = ForgotPasswordPage(driver)

    # Click Forgot Password link
    logger.info("Clicking on Forgot Password link")
    forgot_page.click_forgot_password()

    # Wait for forgot password page
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )

    # Enter username
    logger.info("Entering username for reset")
    forgot_page.enter_username("shrinidhi.ms")  # use valid username

    # Click Reset Password button
    logger.info("Clicking Reset Password button")
    forgot_page.click_reset()

    # Wait for confirmation message page
    message_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//h6"))
    )

    # ================= ASSERTIONS =================

    # Assertion 1: Verify confirmation message is displayed
    message_text = message_element.text
    logger.info(f"Confirmation message: {message_text}")

    assert "Reset Password link sent successfully" in message_text, \
        " Confirmation message not displayed"

    # Assertion 2: Verify URL changed (optional but good)
    assert "sendPasswordReset" in driver.current_url, \
        " Not redirected to confirmation page"

    # =============================================

    # Log success
    logger.info("===== TC7 Passed: Forgot Password flow successful =====")



