
import pytest
import time

from utils.driver_factory import get_driver


def pytest_addoption(parser):

    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests: chrome or edge"
    )


@pytest.fixture
def driver(request):

    browser_name = request.config.getoption("--browser")

    browser = get_driver(browser_name)

    yield browser

    time.sleep(3)

    browser.quit()
