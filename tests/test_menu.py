# Import LoginPage for login action
from pages.login_page import LoginPage

# Import DashboardPage for menu validation
from pages.dashboard_page import DashboardPage

# Import logger
from utils.logger import logger

###-----------------------------TEST CASE- 4 -----------------------------------------------------
# Test function for TC4
def test_menu_visibility_and_clickability(driver):

    # Log start of test case
    logger.info("===== Starting TC4: Validate Menu Items =====")

    # Step 1: Open application URL
    driver.get("https://opensource-demo.orangehrmlive.com")

    # Step 2: Create LoginPage object
    login_page = LoginPage(driver)

    # Step 3: Enter valid username
    login_page.enter_username("Admin")

    # Step 4: Enter valid password
    login_page.enter_password("admin123")

    # Step 5: Click login button
    login_page.click_login()

    # Step 6: Create DashboardPage object
    dashboard_page = DashboardPage(driver)

    # ===== Validate each menu item =====

    # Admin menu
    assert dashboard_page.is_menu_visible(dashboard_page.admin_menu), "Admin menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.admin_menu), "Admin menu not clickable"

    # PIM menu
    assert dashboard_page.is_menu_visible(dashboard_page.pim_menu), "PIM menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.pim_menu), "PIM menu not clickable"

    # Leave menu
    assert dashboard_page.is_menu_visible(dashboard_page.leave_menu), "Leave menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.leave_menu), "Leave menu not clickable"

    # Time menu
    assert dashboard_page.is_menu_visible(dashboard_page.time_menu), "Time menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.time_menu), "Time menu not clickable"

    # Recruitment menu
    assert dashboard_page.is_menu_visible(dashboard_page.recruitment_menu), "Recruitment menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.recruitment_menu), "Recruitment menu not clickable"

    # My Info menu
    assert dashboard_page.is_menu_visible(dashboard_page.myinfo_menu), "My Info menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.myinfo_menu), "My Info menu not clickable"

    # Performance menu
    assert dashboard_page.is_menu_visible(dashboard_page.performance_menu), "Performance menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.performance_menu), "Performance menu not clickable"

    # Dashboard menu
    assert dashboard_page.is_menu_visible(dashboard_page.dashboard_menu), "Dashboard menu not visible"
    assert dashboard_page.is_menu_clickable(dashboard_page.dashboard_menu), "Dashboard menu not clickable"

    # Log success message
    logger.info("All menu items are visible and clickable")