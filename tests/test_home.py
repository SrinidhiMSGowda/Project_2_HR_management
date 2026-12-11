import pytest
from pages.home_page import HomePage
from utils.logger import logger

###-----------------------------TEST CASE- 2 -----------------------------------------------------
def test_home_page_access(driver):

    logger.info("===== Starting TC2: Verify Home Page Accessibility =====")

    # Step 1: Create page object
    home_page = HomePage(driver)

    # Step 2: Open URL
    home_page.open_home_page("https://opensource-demo.orangehrmlive.com")

    # Step 3: Get current URL
    current_url = home_page.get_current_url()
    logger.info(f"Current URL: {current_url}")

    # Step 4: Validate home page loaded
    assert home_page.is_home_page_loaded(), "Home page did not load properly"

    logger.info("Home page loaded successfully")