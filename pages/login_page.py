# importing By class to locate elements (like name, xpath, etc.)
from selenium.webdriver.common.by import By

# importing BasePage which has reusable methods like click, send_keys
from pages.base_page import BasePage

# importing WaitUtils to handle waits (important for synchronization)
from utils.wait_utils import WaitUtils

# Import expected conditions (visibility, clickable etc.)
from selenium.webdriver.support import expected_conditions as EC

# Import WebDriverWait for explicit wait
from selenium.webdriver.support.ui import WebDriverWait

# Import logger for logging steps
from utils.logger import logger


# creating LoginPage class and inheriting from BasePage
class LoginPage(BasePage):

    # locator for username input field using NAME attribute
    username_input = (By.NAME, "username")

    # locator for password input field using NAME attribute
    password_input = (By.NAME, "password")

    # locator for login button using XPATH
    login_button = (By.XPATH, "//button[@type='submit']")

    # locator for error message when login fails
    error_message = (By.XPATH, "//p[contains(text(),'Invalid credentials')]")


    # constructor method to initialize driver and wait
    def __init__(self, driver):

        # calling parent class constructor (BasePage)
        super().__init__(driver)

        # creating WaitUtils object to use explicit waits
        self.wait = WaitUtils(driver)

        # Method to check if username field is visible
    def is_username_visible(self):
            # Log step
            logger.info("Checking if username field is visible")

            # Wait until username field becomes visible (max 10 seconds)
            element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.username_input)
            )

            # Return True if element is displayed on screen
            return element.is_displayed()

        # Method to check if password field is visible
    def is_password_visible(self):
            # Log step
            logger.info("Checking if password field is visible")

            # Wait until password field is visible
            element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.password_input)
            )

            # Return True if visible
            return element.is_displayed()

        # Method to check if username field is enabled (can type)
    def is_username_enabled(self):
            # Find username element
            element = self.driver.find_element(*self.username_input)

            # Return True if field is enabled
            return element.is_enabled()

        # Method to check if password field is enabled
    def is_password_enabled(self):
            # Find password element
            element = self.driver.find_element(*self.password_input)

            # Return True if enabled
            return element.is_enabled()


    # method to enter username
    def enter_username(self, username):

        # wait until username field is visible and type the username
        self.wait.wait_for_visibility(self.username_input).send_keys(username)


    # method to enter password
    def enter_password(self, password):

        # wait until password field is visible and type the password
        self.wait.wait_for_visibility(self.password_input).send_keys(password)


    # method to click login button
    def click_login(self):

        # wait until login button is clickable and then click it
        self.wait.wait_for_clickable(self.login_button).click()


    # method to perform complete login action
    def login(self, username, password):

        # call method to enter username
        self.enter_username(username)

        # call method to enter password
        self.enter_password(password)

        # call method to click login button
        self.click_login()

    def logins(self, username, password):

        logger.info("Opening OrangeHRM")

        # Open URL
        self.driver.get("https://opensource-demo.orangehrmlive.com")

        logger.info("Entering username")

        # Enter username
        self.wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        ).send_keys(username)

        logger.info("Entering password")

        # Enter password
        self.driver.find_element(By.NAME, "password").send_keys(password)

        logger.info("Clicking login")

        # Click login
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        logger.info("Waiting for Dashboard")

        # WAIT FOR DASHBOARD (CRITICAL FIX)
        self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
        )





    # method to check if error message is visible (invalid login case)
    def is_error_visible(self):
        try:
            element = self.wait.wait_for_visibility(self.error_message)
            return element
        except:
            return None

        # # wait for error message to be visible and return the element
        # return self.wait.wait_for_visibility(self.error_message)