from selenium.webdriver.common.by import By
# Import WebDriverWait for explicit wait
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions
from selenium.webdriver.support import expected_conditions as EC

# Import logger
from utils.logger import logger

from pages.base_page import BasePage

from selenium.common.exceptions import StaleElementReferenceException

from utils.wait_utils import WaitUtils

class AdminPage(BasePage):

    # Locator for Admin menu
    admin_menu = (By.XPATH, "//span[text()='Admin']")

    # Locator for Add button
    add_button = (By.XPATH, "//button[text()=' Add ']")

    # Locator for username field
    username_field = (By.XPATH, "//label[text()='Username']/../following-sibling::div//input")

    # Locator for password field
    password_field = (By.XPATH, "//label[text()='Password']/../following-sibling::div//input")

    # Locator for confirm password
    confirm_password = (By.XPATH, "//label[text()='Confirm Password']/../following-sibling::div//input")

    # Locator for save button
    save_button = (By.XPATH, "//button[text()=' Save ']")

    # # Locator for search field
    # search_field = (By.XPATH, "//label[text()='Username']/../following-sibling::div//input")")

    # Locator for search button
    search_button = (By.XPATH, "//button[normalize-space()='Search']")

    # User role dropdown
    user_role_dropdown = (By.XPATH, "//label[text()='User Role']/../following-sibling::div")

    # Employee name input
    employee_name_input = (By.XPATH,"//input[@placeholder='Type for hints...']")

    # Status dropdown
    status_dropdown = (By.XPATH, "//label[text()='Status']/../following-sibling::div")

    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")

    # USERNAME_CELLS = (By.XPATH, "//div[@role='row']//div[2]")
    USERNAME_CELLS = (By.XPATH, "//div[@role='row']//div[@role='cell'][2]")

    # Constructor
    def __init__(self, driver):
        super().__init__(driver)
        # Store driver
        self.driver = driver

    # Click Admin menu
    def go_to_admin(self):
        wait = WebDriverWait(self.driver, 15)

        admin_menu = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='Admin']"))
        )
        admin_menu.click()

        # VERY IMPORTANT → wait for page to load
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//h5[text()='System Users']"))
        )

    # Click Add button
    def click_add(self):
        logger.info("Clicking Add button")
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.add_button)
        ).click()

    # Enter username
    def enter_username(self, username):
        logger.info("Entering new username")
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username_field)
        ).send_keys(username)

    # Enter password
    def enter_password(self, password):
        logger.info("Entering password")
        self.driver.find_element(*self.password_field).send_keys(password)

    # Enter confirm password
    def enter_confirm_password(self, password):
        logger.info("Entering confirm password")
        self.driver.find_element(*self.confirm_password).send_keys(password)

    # Click save
    def click_save(self):
        # Click on Save button
        self.driver.find_element(*self.save_button).click()

        # Wait until success message appears (user created)

        # Wait for user list page (Admin page reload)
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("admin")
        )


    def search_user(self, username):

        wait = WebDriverWait(self.driver, 15)

        # Wait for Admin page to fully load (IMPORTANT)
        wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h5[text()='System Users']"))
        )

        # Locate username search field (CORRECT locator)
        username_field = wait.until(
            EC.visibility_of_element_located((By.XPATH, "(//input[@class='oxd-input oxd-input--active'])[2]"))
        )

        username_field.clear()
        username_field.send_keys(username)

        # Click Search button
        search_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Search']"))
        )
        search_btn.click()

    def is_user_present(self, username):
        rows = self.driver.find_elements(By.XPATH, "//div[@role='row']")

        for row in rows:
            print("ROW DATA:", row.text)
            if username in row.text:
                return True
        return False

    def select_user_role(self):
        # Log step for tracking execution in logs
        logger.info("Selecting user role")

        # Click on User Role dropdown to open options
        self.driver.find_element(*self.user_role_dropdown).click()

        # Select 'ESS' option from dropdown
        self.driver.find_element(By.XPATH, "//span[text()='ESS']").click()


    def enter_employee_name(self, name):

        wait = WebDriverWait(self.driver, 10)

        employee_field = wait.until(
            EC.visibility_of_element_located(
                (self.employee_name_input)
            )
        )

        employee_field.clear()
        employee_field.send_keys(name)

        # Wait for dropdown suggestion and click
        wait.until(
            EC.visibility_of_element_located((By.XPATH, "//div[@role='listbox']//span"))
        ).click()


    def select_status(self):
        # Log step to indicate status selection
        logger.info("Selecting user status")

        # Click on Status dropdown
        self.driver.find_element(*self.status_dropdown).click()

        # Select 'Enabled' option
        self.driver.find_element(By.XPATH, "//span[text()='Enabled']").click()

    # Method to get usernames from result table
    def get_usernames_from_table(self):
        # for _ in range(3):  # retry 3 times
        #     try:
        #         rows = self.driver.find_elements(*self.USERNAME_CELLS)
        #         return [row.text.strip() for row in rows]
        #     except StaleElementReferenceException:
        #         pass
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.USERNAME_CELLS)
        )

        rows = self.driver.find_elements(*self.USERNAME_CELLS)

        usernames = [row.text.strip() for row in rows]

        return usernames
        # Wait for table rows to be visible
        rows = self.wait.wait_for_presence(self.USERNAME_CELLS)

        usernames = []

        for row in rows:
            usernames.append(row.text)

        return usernames

    def click_search(self):
        """
        Clicks on the Search button in Admin page
        """

        try:
            # Wait until search button is clickable
            search_btn = self.wait.wait_for_clickable(self.SEARCH_BUTTON)

            # Click the search button
            search_btn.click()

            # Log success message
            logger.info("Clicked on Search button successfully")

        except Exception as e:
            # Log error if something fails
            logger.error(f"Failed to click Search button: {str(e)}")

            # Raise exception to fail the test
            raise