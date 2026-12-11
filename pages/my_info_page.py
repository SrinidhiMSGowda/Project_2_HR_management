# Import required Selenium classes for locating elements
from selenium.webdriver.common.by import By

# Import WebDriverWait for explicit waits
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions for waits
from selenium.webdriver.support import expected_conditions as EC


class MyInfoPage:

    def __init__(self, driver):
        # Store driver instance so we can use it in all methods
        self.driver = driver

        # Locator for "My Info" main menu
        self.my_info_menu = (By.XPATH, "//span[text()='My Info']")

        # Locator for submenu items (generic locator for all menu links)
        self.submenu_items = (By.XPATH, "//div[contains(@class,'orangehrm-edit-employee-navigation')]//a")

    def get_current_url(self):
        # Return current page URL
        return self.driver.current_url


    def click_my_info(self):
        # Wait until "My Info" menu is clickable
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.my_info_menu)
        )

        # Click on "My Info" menu
        element.click()


    def get_all_submenus(self):
        # Wait until all submenu items are visible
        elements = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_all_elements_located(self.submenu_items)
        )

        # Return list of submenu WebElements
        return elements


    def get_submenu_texts(self):
        # Get all submenu elements
        elements = self.get_all_submenus()

        # Extract text from each element and store in list
        return [el.text for el in elements]


    def click_submenu_by_name(self, name):
        # Get all submenu elements
        elements = self.get_all_submenus()

        # Loop through each submenu
        for el in elements:
            # Check if text matches the given name
            if el.text.strip() == name:
                # Click on matching submenu
                el.click()
                return True

        # Return False if submenu not found
        return False

    def click_submenu(self, menu_name):
        # Wait until submenu elements are visible
        elements = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_all_elements_located(self.submenu_items)
        )

        # Loop through all submenu elements
        for el in elements:
            # Compare text (case-insensitive)
            if menu_name.lower() in el.text.lower():
                # Click the submenu
                el.click()
                return True

        # Return False if not found
        return False

    def get_page_header(self):
        # Wait until header element is visible on page
        header = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "h6"))
        )

        # Return header text
        return header.text