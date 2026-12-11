# Import pytest for parameterization
import pytest

# Import page classes
from pages.login_page import LoginPage
from pages.my_info_page import MyInfoPage

# Import logger
from utils.logger import logger

# Import Selenium waits
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

###-----------------------------TEST CASE- 8 -----------------------------------------------------

# Parameterization: (Menu Name, Expected URL keyword)
@pytest.mark.parametrize("menu_name, expected_url", [

    ("Personal Details", "viewPersonalDetails"),
    ("Contact Details", "contactDetails"),
    ("Emergency Contacts", "viewEmergencyContacts"),
    ("Dependents", "viewDependents"),
    ("Immigration", "viewImmigration"),
    ("Job", "viewJobDetails"),
    ("Salary", "viewSalaryList"),
    ("Report-to", "viewReportToDetails"),
    ("Qualifications", "viewQualifications"),
    ("Memberships", "viewMemberships")

])
def test_my_info_each_menu_navigation(driver, menu_name, expected_url):

    # Log test start for each menu
    logger.info(f"===== TC8: Validating menu -> {menu_name} =====")

    # Open application URL
    driver.get("https://opensource-demo.orangehrmlive.com")

    # Wait until login page loads
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )

    # Create LoginPage object
    login_page = LoginPage(driver)

    # Perform login
    login_page.login("Admin", "admin123")

    # Wait until dashboard loads
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//span[text()='My Info']"))
    )

    # Create MyInfoPage object
    my_info_page = MyInfoPage(driver)

    # Navigate to My Info
    logger.info("Clicking My Info menu")
    my_info_page.click_my_info()

    # Wait for submenu items
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class,'orangehrm-edit-employee-navigation')]//a"))
    )

    # ================= ASSERTION 1 =================
    # Verify submenu is present

    submenu_list = my_info_page.get_submenu_texts()

    logger.info(f"Available submenus: {submenu_list}")

    assert any(menu_name.lower() in item.lower() for item in submenu_list), \
        f" {menu_name} not present"

    # ================= ASSERTION 2 =================
    # Click submenu

    logger.info(f"Clicking submenu: {menu_name}")

    clicked = my_info_page.click_submenu(menu_name)

    assert clicked, f" Unable to click {menu_name}"

    # ================= ASSERTION 3 =================
    # Verify correct page opened using URL

    WebDriverWait(driver, 10).until(
        EC.url_contains(expected_url)
    )

    current_url = my_info_page.get_current_url()

    logger.info(f"Current URL: {current_url}")

    assert expected_url in current_url, \
        f" {menu_name} did not open correct page"

    # ================= ASSERTION 4 =================
    # Verify page header is visible

    header = my_info_page.get_page_header()

    logger.info(f"Page header: {header}")

    assert header != "", f"Header not visible for {menu_name}"

    # Log success
    logger.info(f"===== TC8 Passed for {menu_name} =====")