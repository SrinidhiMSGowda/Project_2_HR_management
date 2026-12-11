# importing By class to locate elements (like xpath, name, etc.)
from selenium.webdriver.common.by import By

# importing BasePage to reuse common methods (like click, find, etc.)
from pages.base_page import BasePage

# importing WaitUtils to handle explicit waits
from utils.wait_utils import WaitUtils

from utils.logger import logger

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC


# creating DashboardPage class and inheriting from BasePage
class DashboardPage(BasePage):

    # locator for dashboard header (used to confirm login success)
    dashboard_header = (By.XPATH, "//h6[text()='Dashboard']")

    # locator for profile icon (top-right user menu)
    profile_icon = (By.XPATH, "//span[@class='oxd-userdropdown-tab']")

    # locator for logout option inside dropdown
    logout_button = (By.XPATH, "//a[text()='Logout']")

    profile_menu = (By.XPATH, "//span[@class='oxd-userdropdown-tab']")

    admin_menu = (By.XPATH, "//span[text()='Admin']")
    pim_menu = (By.XPATH, "//span[text()='PIM']")
    leave_menu = (By.XPATH, "//span[text()='Leave']")
    time_menu = (By.XPATH, "//span[text()='Time']")
    recruitment_menu = (By.XPATH, "//span[text()='Recruitment']")
    myinfo_menu = (By.XPATH, "//span[text()='My Info']")
    performance_menu = (By.XPATH, "//span[text()='Performance']")
    dashboard_menu = (By.XPATH, "//span[text()='Dashboard']")

    ADMIN_MENU = (By.XPATH, "//span[text()='Admin']")






    # constructor method to initialize driver and wait
    def __init__(self, driver):

        # calling BasePage constructor to initialize driver
        super().__init__(driver)

        # creating WaitUtils object for handling waits
        self.wait = WaitUtils(driver)
        self.driver = driver


    # method to check if dashboard is visible (login success validation)
    def is_dashboard_visible(self):

        # wait until dashboard header is visible and return the element
        return self.wait.wait_for_visibility(self.dashboard_header)



    def is_dashboard_loaded(self):
        print("Checking dashboard visibility ...")
        return self.wait.wait_for_visibility(self.dashboard_header)

    # method to perform logout action
    # def logout(self):
    #
    #     # wait until profile icon is clickable and click it (opens dropdown)
    #     self.wait.wait_for_clickable(self.profile_icon).click()
    #
    #     # wait until logout button is clickable and click it
    #     self.wait.wait_for_clickable(self.logout_button).click()

    def logout(self):
        wait = WebDriverWait(self.driver, 10)

        # Step 1: Wait for profile menu to be clickable
        logger.info("Waiting for profile menu")
        profile = wait.until(EC.element_to_be_clickable(self.profile_menu))

        logger.info("Clicking on profile menu")
        profile.click()

        # Step 2: Wait for logout button
        logger.info("Waiting for logout button")
        logout_btn = wait.until(EC.element_to_be_clickable(self.logout_button))

        logger.info("Clicking on logout button")
        logout_btn.click()

    def go_to_admin(self):
        """
        Navigate to Admin module from Dashboard
        """

        try:
            # Wait until Admin menu is clickable
            admin_menu = self.wait.wait_for_clickable(self.ADMIN_MENU)

            # Click on Admin menu
            admin_menu.click()

            # Log success
            logger.info("Navigated to Admin page successfully")

        except Exception as e:
            # Log failure
            logger.error(f"Failed to navigate to Admin page: {str(e)}")

            # Raise exception to fail test
            raise



    # Generic method to check visibility of any menu
    def is_menu_visible(self, locator):
        # Log step
        logger.info(f"Checking visibility of menu")

        # Wait until element is visible (max 10 sec)
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

        # Return True if visible
        return element.is_displayed()

    # Generic method to check clickability of any menu
    def is_menu_clickable(self, locator):
        # Log step
        logger.info(f"Checking clickability of menu")

        # Wait until element is clickable
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )

        # Return True if enabled (clickable)
        return element.is_enabled()

    def logout(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        # Click profile menu
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.profile_menu)
        ).click()

        # Click logout button
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.logout_button)
        ).click()

        # Wait until login page loads (username field visible)
        WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(("name", "username"))
        )