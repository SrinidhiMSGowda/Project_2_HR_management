from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import logger



class PIMPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_employee(self, first, middle, last):

        logger.info("Navigating to PIM")

        # Click PIM menu
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='PIM']"))
        ).click()

        logger.info("Clicking Add Employee")

        # Click Add button
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//text()=' Add ']"))
        ).click()

        logger.info("Entering employee details")

        # First name
        self.wait.until(
            EC.presence_of_element_located((By.NAME, "firstName"))
        ).send_keys(first)

        # Middle name
        self.driver.find_element(By.NAME, "middleName").send_keys(middle)

        # Last name
        self.driver.find_element(By.NAME, "lastName").send_keys(last)

        self.driver.find_element(By.XPATH, "//label[text()='Employee Id']/following::input[1]").send_keys("0446")

        logger.info("Saving employee")

        # Click Save
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        logger.info("Waiting for Personal Details page")

        # WAIT (VERY IMPORTANT)
        self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//h6[text()='Personal Details']"))
        )