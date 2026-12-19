from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.navigation_page import NavigationPage


def test_browser_back_forward_and_refresh(driver):

    navigation_page = NavigationPage(driver)

    # Open home page
    navigation_page.open_home_page()

    assert driver.current_url == "https://the-internet.herokuapp.com/"

    # Navigate to login page
    navigation_page.click_login_link()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url

    # Navigate back
    navigation_page.go_back()

    WebDriverWait(driver, 10).until(
        EC.url_to_be("https://the-internet.herokuapp.com/")
    )

    assert driver.current_url == "https://the-internet.herokuapp.com/"

    # Navigate forward
    navigation_page.go_forward()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url

    # Refresh the page
    navigation_page.refresh_page()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url