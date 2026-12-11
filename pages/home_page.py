from utils.logger import logger


class HomePage:

    def __init__(self, driver):
        self.driver = driver

    def open_home_page(self, url):
        # Step 1: Launch application URL
        logger.info("Opening home page URL")
        self.driver.get(url)

    def get_current_url(self):
        # Step 2: Get current URL
        return self.driver.current_url

    def is_home_page_loaded(self):
        # Step 3: Validate home page loaded
        current_url = self.driver.current_url
        return "orangehrmlive" in current_url