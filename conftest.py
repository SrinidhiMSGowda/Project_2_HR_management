import pytest
from utils.driver_factory import get_driver


# def pytest_addoption(parser):
#     parser.addoption(
#         "--browser",
#         action="store",
#         default="chrome",
#         help="Browser to run tests"
#     )


@pytest.fixture
def driver(request):
    browser = "chrome"
    driver = get_driver(browser)
    yield driver
    driver.quit()