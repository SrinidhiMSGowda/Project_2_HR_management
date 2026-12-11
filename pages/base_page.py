# importing By is not required here directly, but usually used in child classes
# so we don’t import it here (clean design)
from utils.wait_utils import WaitUtils
import logging

# creating BasePage class (parent class for all pages)
class BasePage:

    # constructor method to initialize driver
    def __init__(self, driver):

        # storing driver instance so all child classes can use it
        self.driver = driver
        self.wait = WaitUtils(driver)

    # method to find element on page
    def find_element(self, by, value):

        # locating element using driver and returning it
        return self.driver.find_element(by, value)


    # method to click on any element
    def click(self, by, value):

        # first find the element and then perform click action
        self.find_element(by, value).click()


    # method to send text into input field
    def send_keys(self, by, value, text):

        # first find the element and then type given text
        self.find_element(by, value).send_keys(text)