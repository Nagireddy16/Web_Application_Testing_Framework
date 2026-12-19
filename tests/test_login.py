
import pytest

from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

logger = get_logger(__name__)
@pytest.mark.smoke
def test_valid_login(driver):

    logger.info("Starting valid login test")

    login_page = LoginPage(driver)

    login_page.open_login_page()
    logger.info("Opened login page")

    login_page.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    logger.info("Entered username and password")

    assert "/secure" in driver.current_url

    assert "You logged into a secure area!" in (
        login_page.get_flash_message()
    )

    logger.info("Valid login test passed")
@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, expected_message",
    [
        (
            "invaliduser",
            "SuperSecretPassword!",
            "Your username is invalid!"
        ),
        (
            "tomsmith",
            "wrongpassword",
            "Your password is invalid!"
        )
    ]
)
def test_invalid_login(driver, username, password, expected_message):

    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(username, password)

    assert expected_message in login_page.get_flash_message()

    assert "/login" in driver.current_url
