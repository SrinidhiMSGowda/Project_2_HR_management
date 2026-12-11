# Import By class to locate elements
from selenium.webdriver.common.by import By

# Import WebDriverWait for explicit wait
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions
from selenium.webdriver.support import expected_conditions as EC

# Import logger for logging steps
from utils.logger import logger


# Create ForgotPasswordPage class
class ForgotPasswordPage:

    # Locator for "Forgot your password?" link
    forgot_password_link = (By.XPATH, "//p[contains(@class,'orangehrm-login-forgot')]")

    # Locator for username input field
    username_input = (By.NAME, "username")

    # Locator for Reset Password button
    reset_button = (By.XPATH, "//button[normalize-space()='Reset Password']")

    # Locator for success message
    success_message = (By.XPATH, "//h6[text()='Reset Password link sent successfully']")


    # Constructor method to initialize driver
    def __init__(self, driver):
        self.driver = driver  # Store driver instance


    def click_forgot_password(self):
        # Log action
        logger.info("Waiting for Forgot Password link to be clickable")

        # Wait for page to load completely first
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        )

        # Now wait for forgot password link
        forgot_link = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, "//p[contains(@class,'orangehrm-login-forgot')]"))
        )

        # Click using JS (VERY IMPORTANT FIX)
        self.driver.execute_script("arguments[0].click();", forgot_link)

        logger.info("Clicked on Forgot Password link successfully")
    #
    #
    # Method to enter username
    def enter_username(self, username):
        logger.info(f"Entering username: {username}")  # Log username

        # Wait until input field is visible
        username_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username_input)
        )

        username_field.clear()  # Clear existing text
        username_field.send_keys(username)  # Enter username


    # Method to click reset password
    def click_reset(self):
        logger.info("Clicking Reset Password button")  # Log action

        # Wait until button clickable and click
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.reset_button)
        ).click()


    # Method to validate success message
    def is_reset_successful(self):
        logger.info("Checking for success message")  # Log validation

        # Wait until success message appears
        message = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.success_message)
        )

        return message.is_displayed()  # Return True if visible


    def is_username_field_displayed(self):
        # Wait until username field is visible on the page
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username_input)
        )

        # Return True if displayed, False otherwise
        return element.is_displayed()


    def is_reset_button_displayed(self):
        # Wait until Reset Password button is visible
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.reset_button)
        )

        # Return True if displayed, False otherwise
        return element.is_displayed()