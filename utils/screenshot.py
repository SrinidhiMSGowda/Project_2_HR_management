# importing os module to work with folders
import os

# importing datetime to create unique file names
from datetime import datetime


# function to take screenshots
def take_screenshot(driver, name="screenshots"):

    # checking if "screenshots" folder exists
    if not os.path.exists("screenshots"):

        # if not exists → create the folder
        os.makedirs("screenshots")


    # getting current timestamp (to avoid file overwrite)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # creating file name with folder + name + timestamp
    file_name = f"screenshots/{name}_{timestamp}.png"

    # capturing screenshots and saving to file
    driver.save_screenshot(file_name)

    # returning file path (optional use)
    return file_name