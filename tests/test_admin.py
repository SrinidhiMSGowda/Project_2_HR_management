from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_page import AdminPage
from utils.logger import logger
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.pim_page import PIMPage

###-----------------------------TEST CASE- 5 -----------------------------------------------------

def test_create_user_and_login(driver):
    logger.info("===== TEST STARTED =====")

    # # Open application
    driver.get("https://opensource-demo.orangehrmlive.com")

    # LOGIN
    login = LoginPage(driver)
    login.login("Admin", "admin123")

    # CREATE EMPLOYEE
    pim = PIMPage(driver)
    employee_name = "Shrinidhi MS"
    employee_id = "0446"
    pim.add_employee(employee_name, "G", "G")

    # Create AdminPage object
    admin_page = AdminPage(driver)

    # Navigate to Admin menu
    admin_page.go_to_admin()

    # Click Add button
    admin_page.click_add()

    # Create test user data
    new_username = "shrinidhi.ms"
    new_password = "Shrinidhi@2026"

    # Enter username
    admin_page.enter_username(new_username)

    # Enter password
    admin_page.enter_password(new_password)

    # Enter confirm password
    admin_page.enter_confirm_password(new_password)

    admin_page.select_user_role()
    admin_page.enter_employee_name("Shrinidhi MS")  # example valid employee
    admin_page.select_status()

    # Click save
    admin_page.click_save()

    logger.info("Clicked Save - waiting for user creation")
    print("Current URL after save:", driver.current_url)

    # Wait for success message
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'oxd-toast')]"))
    )

    # Logout
    driver.find_element(By.CLASS_NAME, "oxd-userdropdown-tab").click()

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']"))
    ).click()

    # Wait for login page
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
    login_page = LoginPage(driver)
    # Login with new user
    login_page.enter_username(new_username)
    login_page.enter_password(new_password)
    login_page.click_login()

    WebDriverWait(driver, 10).until(
        lambda d: "dashboard" in d.current_url

    )

    # Validate login success
    assert "dashboard" in driver.current_url.lower(), "New user login failed"

    logger.info("New user created and login successful")


###-----------------------------TEST CASE- 6 -----------------------------------------------------


def test_validate_user_in_list(driver):
    logger.info("===== TEST STARTED =====")
    # Step 1: Login as Admin (VERY IMPORTANT)
    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")

    # Step 2: Navigate to Admin page
    dashboard_page = DashboardPage(driver)
    dashboard_page.go_to_admin()

    admin_page = AdminPage(driver)

    expected_username = "shrinidhi.ms"  # same user created earlier

    # Step 3: Search user
    admin_page.enter_username(expected_username)
    admin_page.click_search()

    # Step 4: Get results
    actual_usernames = admin_page.get_usernames_from_table()

    # Step 5: Assertion
    assert expected_username in actual_usernames, \
        f"User '{expected_username}' not found in Admin user list"

    # #
